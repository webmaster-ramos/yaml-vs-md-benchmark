#!/usr/bin/env python3
"""Benchmark runner: send prompts to Claude API, collect responses, score accuracy.

Usage:
    # Run all cases on Haiku via API:
    python runner.py --model claude-haiku-4-5-20251001 --cases all --sizes s,m

    # Run specific case:
    python runner.py --model claude-haiku-4-5-20251001 --cases case2-products --sizes s

    # Dry run (show prompts, don't call API):
    python runner.py --dry-run --cases case2-products --sizes s --formats json,md
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("pip install anthropic")
    sys.exit(1)

DATA_DIR = Path(__file__).parent / "data"
QUESTIONS_DIR = Path(__file__).parent / "questions"
RESULTS_DIR = Path(__file__).parent / "results"

ALL_FORMATS = ["json", "yaml", "md", "txt", "toon"]
ALL_SIZES = ["s", "m", "l"]
ALL_CASES = [
    "case1-instructions", "case2-products", "case3-tasks", "case4-rules",
    "case5-fewshot", "case6-hierarchy", "case7-api-docs", "case8-output",
]


def load_questions(case):
    path = QUESTIONS_DIR / f"{case}.json"
    if not path.exists():
        return None
    with open(path) as f:
        return json.load(f)


def load_ground_truth():
    path = QUESTIONS_DIR / "ground_truth.json"
    if not path.exists():
        return {}
    with open(path) as f:
        return json.load(f)


def build_prompt(data_text, question_text, fmt):
    """Build a prompt: data in context + question."""
    return f"""Here is some data in {fmt.upper()} format:

{data_text}

Based on the data above, answer the following question. Be precise and concise.
If the answer is a number, give just the number. If it's a list, give a clean list.

Question: {question_text}"""


def build_case8_prompt(data_text):
    """Case 8 is self-contained - the prompt IS the input file."""
    return data_text


def call_api(client, model, prompt, temperature=0, max_tokens=2048):
    """Make a single API call."""
    try:
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}],
        )
        return {
            "text": response.content[0].text,
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "stop_reason": response.stop_reason,
        }
    except Exception as e:
        return {"error": str(e), "text": "", "input_tokens": 0, "output_tokens": 0}


def run_benchmark(args):
    """Main benchmark loop."""
    client = anthropic.Anthropic()
    ground_truth = load_ground_truth()

    cases = ALL_CASES if args.cases == "all" else args.cases.split(",")
    sizes = args.sizes.split(",")
    formats = args.formats.split(",") if args.formats else ALL_FORMATS
    model = args.model
    runs = args.runs

    results = []
    total_input = 0
    total_output = 0
    call_count = 0

    print(f"\nBenchmark: {model}")
    print(f"Cases: {cases}")
    print(f"Sizes: {sizes}")
    print(f"Formats: {formats}")
    print(f"Runs: {runs}")
    print(f"{'Dry run' if args.dry_run else 'LIVE'}")
    print("=" * 60)

    for case in cases:
        questions_data = load_questions(case)
        if not questions_data:
            print(f"\n  SKIP {case}: no questions file")
            continue

        questions = questions_data.get("questions", [])
        case_gt = ground_truth.get(case, {})

        print(f"\n  {case} ({len(questions)} questions)")

        for size in sizes:
            for fmt in formats:
                input_file = DATA_DIR / case / f"input-{size}.{fmt}"
                if not input_file.exists():
                    continue

                data_text = input_file.read_text()

                for q in questions:
                    # Check if this question applies to this size
                    if "sizes" in q and size not in q["sizes"]:
                        continue

                    q_id = q["id"]

                    # Get ground truth for this question + size
                    gt = case_gt.get(size, {}).get(q_id)

                    for run_idx in range(runs):
                        # Build prompt
                        if case == "case8-output":
                            prompt = build_case8_prompt(data_text)
                        else:
                            prompt = build_prompt(
                                data_text,
                                q.get("question", ""),
                                fmt,
                            )

                        if args.dry_run:
                            print(f"    [{fmt:4s}|{size}|{q_id}|r{run_idx+1}] prompt={len(prompt)} chars (dry run)")
                            results.append({
                                "case": case, "size": size, "format": fmt,
                                "question_id": q_id, "run": run_idx + 1,
                                "model": model, "dry_run": True,
                                "prompt_chars": len(prompt),
                            })
                            continue

                        # Call API
                        resp = call_api(client, model, prompt)
                        call_count += 1
                        total_input += resp.get("input_tokens", 0)
                        total_output += resp.get("output_tokens", 0)

                        result = {
                            "case": case,
                            "size": size,
                            "format": fmt,
                            "question_id": q_id,
                            "run": run_idx + 1,
                            "model": model,
                            "input_tokens": resp.get("input_tokens", 0),
                            "output_tokens": resp.get("output_tokens", 0),
                            "response": resp.get("text", ""),
                            "error": resp.get("error"),
                            "ground_truth": gt,
                        }
                        results.append(result)

                        status = "ERR" if resp.get("error") else "OK"
                        answer_preview = resp.get("text", "")[:60].replace("\n", " ")
                        print(f"    [{fmt:4s}|{size}|{q_id}|r{run_idx+1}] {status} in={resp.get('input_tokens',0)} out={resp.get('output_tokens',0)} | {answer_preview}")

                        # Small delay to avoid rate limiting
                        if call_count % 10 == 0:
                            time.sleep(1)

    # Save results
    RESULTS_DIR.mkdir(exist_ok=True)
    model_short = model.replace("claude-", "").replace("-20251001", "").replace("-20250514", "")
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    output_file = RESULTS_DIR / f"accuracy_{model_short}_{timestamp}.json"

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\n{'=' * 60}")
    print(f"Done. {call_count} API calls.")
    print(f"Total tokens: {total_input:,} input + {total_output:,} output")
    print(f"Results: {output_file}")

    # Estimate cost
    pricing = {
        "claude-opus-4-6": (15, 75),
        "claude-sonnet-4-6": (3, 15),
        "claude-haiku-4-5-20251001": (0.80, 4),
    }
    if model in pricing:
        inp, outp = pricing[model]
        cost = total_input / 1_000_000 * inp + total_output / 1_000_000 * outp
        print(f"Estimated cost: ${cost:.2f}")


def main():
    parser = argparse.ArgumentParser(description="Benchmark runner for format comparison")
    parser.add_argument("--model", default="claude-haiku-4-5-20251001",
                        help="Model ID (default: haiku)")
    parser.add_argument("--cases", default="all",
                        help="Comma-separated case names or 'all'")
    parser.add_argument("--sizes", default="s,m,l",
                        help="Comma-separated sizes (default: s,m,l)")
    parser.add_argument("--formats", default=None,
                        help="Comma-separated formats (default: all)")
    parser.add_argument("--runs", type=int, default=1,
                        help="Number of runs per combination (default: 1)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Don't call API, just show what would be done")

    args = parser.parse_args()
    run_benchmark(args)


if __name__ == "__main__":
    main()

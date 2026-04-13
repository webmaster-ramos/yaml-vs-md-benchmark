#!/usr/bin/env python3
"""Score accuracy of benchmark results against ground truth.

Usage:
    python scorer.py results/accuracy_haiku-4-5_*.json
    python scorer.py results/accuracy_haiku-4-5_*.json --summary
"""

import argparse
import json
import re
import sys
from pathlib import Path
from collections import defaultdict

QUESTIONS_DIR = Path(__file__).parent / "questions"


def load_ground_truth():
    path = QUESTIONS_DIR / "ground_truth.json"
    with open(path) as f:
        return json.load(f)


def normalize(text):
    """Normalize text for comparison: lowercase, strip, collapse whitespace."""
    if text is None:
        return ""
    return re.sub(r"\s+", " ", str(text).lower().strip())


def extract_number(text):
    """Extract first number from text."""
    match = re.search(r"-?[\d,]+\.?\d*", str(text).replace(",", ""))
    if match:
        try:
            return float(match.group())
        except ValueError:
            return None
    return None


def extract_names_list(text):
    """Extract a list of names/items from response text."""
    text = str(text)
    # Try to find list items (- item, * item, 1. item, numbered)
    items = re.findall(r"(?:^|\n)\s*(?:[-*•]|\d+\.)\s*(.+?)(?:\n|$)", text)
    if items:
        return [normalize(i.split(" - ")[0].split(",")[0].strip()) for i in items]
    # Fallback: split by newlines or commas
    parts = re.split(r"[,\n]", text)
    return [normalize(p) for p in parts if normalize(p)]


def score_exact_match(response, expected):
    """Score: does response contain the exact expected value?"""
    resp_norm = normalize(response)
    exp_norm = normalize(str(expected))
    return 1.0 if exp_norm in resp_norm else 0.0


def score_numeric(response, expected, tolerance_pct=2):
    """Score: is the number in response within tolerance of expected?"""
    resp_num = extract_number(response)
    exp_num = float(expected) if expected is not None else None
    if resp_num is None or exp_num is None:
        return 0.0
    if exp_num == 0:
        return 1.0 if abs(resp_num) < 0.01 else 0.0
    diff_pct = abs(resp_num - exp_num) / abs(exp_num) * 100
    return 1.0 if diff_pct <= tolerance_pct else 0.0


def score_set_match(response, expected_list):
    """Score: what fraction of expected items appear in response?"""
    if not expected_list:
        return 1.0
    resp_norm = normalize(response)
    found = 0
    for item in expected_list:
        if isinstance(item, dict):
            # Check if all values of dict appear in response
            values = [normalize(str(v)) for v in item.values()]
            if all(v in resp_norm for v in values):
                found += 1
        else:
            if normalize(str(item)) in resp_norm:
                found += 1
    return found / len(expected_list)


def score_result(result, ground_truth):
    """Score a single result against ground truth."""
    case = result["case"]
    size = result["size"]
    q_id = result["question_id"]

    gt_case = ground_truth.get(case, {})
    gt_size = gt_case.get(size, {})
    expected = gt_size.get(q_id)

    response = result.get("response", "")

    if expected is None:
        # No ground truth - can't score automatically
        return {"score": None, "method": "no_gt", "expected": None}

    # Determine scoring method based on expected type
    if isinstance(expected, (int, float)):
        score = score_numeric(response, expected)
        return {"score": score, "method": "numeric", "expected": expected}

    elif isinstance(expected, list):
        score = score_set_match(response, expected)
        return {"score": score, "method": "set_match", "expected": f"{len(expected)} items"}

    elif isinstance(expected, dict):
        # Check all values present in response
        resp_norm = normalize(response)
        values = [normalize(str(v)) for v in expected.values()]
        found = sum(1 for v in values if v in resp_norm)
        score = found / len(values) if values else 1.0
        return {"score": score, "method": "dict_match", "expected": expected}

    elif isinstance(expected, str):
        score = score_exact_match(response, expected)
        return {"score": score, "method": "exact", "expected": expected}

    elif isinstance(expected, bool):
        resp_lower = response.lower()
        if expected:
            score = 1.0 if any(w in resp_lower for w in ["yes", "true", "429"]) else 0.0
        else:
            score = 1.0 if any(w in resp_lower for w in ["no", "false", "none"]) else 0.0
        return {"score": score, "method": "boolean", "expected": expected}

    return {"score": None, "method": "unknown_type", "expected": expected}


def score_case8(results):
    """Special scoring for output format comparison."""
    scores = []
    for r in results:
        if r["case"] != "case8-output":
            continue
        fmt = r["format"]
        response = r.get("response", "")
        output_tokens = r.get("output_tokens", 0)

        # Check format compliance
        if fmt == "json":
            has_format = "{" in response and "}" in response
        elif fmt == "yaml":
            has_format = ":" in response and not response.strip().startswith("{")
        elif fmt == "md":
            has_format = "|" in response or "#" in response
        elif fmt == "toon":
            has_format = True  # TOON is new, hard to validate
        else:
            has_format = True

        scores.append({
            "case": r["case"], "size": r["size"], "format": fmt,
            "output_tokens": output_tokens,
            "format_compliance": 1.0 if has_format else 0.0,
            "question_id": r.get("question_id", "c8q1"),
        })
    return scores


def main():
    parser = argparse.ArgumentParser(description="Score benchmark results")
    parser.add_argument("results_file", help="Path to results JSON")
    parser.add_argument("--summary", action="store_true", help="Show only summary")
    parser.add_argument("--by-case", action="store_true", help="Break down by case")
    args = parser.parse_args()

    with open(args.results_file) as f:
        results = json.load(f)

    ground_truth = load_ground_truth()

    # Score each result
    scored = []
    for r in results:
        if r.get("dry_run") or r.get("error"):
            continue
        s = score_result(r, ground_truth)
        scored.append({**r, **s})

    # Case 8 special scoring
    case8_scores = score_case8(results)

    # Filter to scorable results
    scorable = [s for s in scored if s["score"] is not None]

    if not args.summary:
        print(f"\nDetailed scores ({len(scorable)} scorable results):\n")
        for s in scorable:
            icon = "+" if s["score"] >= 0.8 else ("~" if s["score"] >= 0.5 else "-")
            print(f"  [{icon}] {s['case']:22s} {s['size']} {s['format']:5s} {s['question_id']:6s} score={s['score']:.1f} ({s['method']})")

    # Summary by format
    print(f"\n{'='*60}")
    print(f"ACCURACY SUMMARY")
    print(f"{'='*60}")

    by_format = defaultdict(list)
    for s in scorable:
        by_format[s["format"]].append(s["score"])

    print(f"\nOverall accuracy by format:")
    print(f"  {'Format':<8} {'Avg':>6} {'N':>5} {'Perfect':>8}")
    print(f"  {'-'*30}")
    for fmt in ["json", "yaml", "md", "txt", "toon"]:
        if fmt in by_format:
            scores = by_format[fmt]
            avg = sum(scores) / len(scores)
            perfect = sum(1 for s in scores if s >= 1.0)
            print(f"  {fmt:<8} {avg:>5.1%} {len(scores):>5} {perfect:>5}/{len(scores)}")

    # Summary by case
    if args.by_case:
        print(f"\nAccuracy by case and format:")
        by_case_fmt = defaultdict(lambda: defaultdict(list))
        for s in scorable:
            by_case_fmt[s["case"]][s["format"]].append(s["score"])

        for case in sorted(by_case_fmt):
            print(f"\n  {case}:")
            for fmt in ["json", "yaml", "md", "txt", "toon"]:
                if fmt in by_case_fmt[case]:
                    scores = by_case_fmt[case][fmt]
                    avg = sum(scores) / len(scores)
                    print(f"    {fmt:<8} {avg:>5.1%} ({len(scores)} q)")

    # Summary by size
    by_size = defaultdict(list)
    for s in scorable:
        by_size[s["size"]].append(s["score"])

    print(f"\nAccuracy by size:")
    for size in ["s", "m", "l"]:
        if size in by_size:
            scores = by_size[size]
            avg = sum(scores) / len(scores)
            print(f"  {size}: {avg:.1%} ({len(scores)} results)")

    # Case 8 output tokens
    if case8_scores:
        print(f"\nCase 8 - Output format tokens:")
        for s in sorted(case8_scores, key=lambda x: (x["size"], x["format"])):
            print(f"  {s['size']} {s['format']:5s}: {s['output_tokens']:>6} output tokens (format ok: {s['format_compliance']:.0f})")

    # Save scored results
    output = Path(args.results_file).with_suffix(".scored.json")
    with open(output, "w") as f:
        json.dump({"scored": scored, "case8": case8_scores}, f, indent=2)
    print(f"\nScored results: {output}")


if __name__ == "__main__":
    main()

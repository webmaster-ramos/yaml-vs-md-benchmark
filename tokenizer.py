#!/usr/bin/env python3
"""Count tokens for all format files using Anthropic's tokenizer."""

import json
import sys
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("pip install anthropic")
    sys.exit(1)


def count_tokens(text: str) -> int:
    """Count tokens using Anthropic's tokenizer."""
    client = anthropic.Anthropic()
    response = client.messages.count_tokens(
        model="claude-sonnet-4-6-20250514",
        messages=[{"role": "user", "content": text}],
    )
    return response.input_tokens


def count_tokens_local(text: str) -> int:
    """Count tokens using local tokenizer (no API key needed)."""
    tokenizer = anthropic.Anthropic().get_tokenizer()
    return len(tokenizer.encode(text).ids)


def scan_directory(data_dir: str):
    """Scan all case directories and count tokens for each file."""
    data_path = Path(data_dir)
    results = []

    for case_dir in sorted(data_path.iterdir()):
        if not case_dir.is_dir():
            continue

        case_name = case_dir.name

        for input_file in sorted(case_dir.glob("input-*")):
            suffix = input_file.suffix.lstrip(".")
            stem = input_file.stem  # e.g. input-s

            # Parse size from filename
            size = stem.split("-")[-1] if "-" in stem else "?"

            # Parse format from extension
            fmt = suffix
            if fmt == "yml":
                fmt = "yaml"

            text = input_file.read_text()
            chars = len(text)
            tokens = count_tokens_local(text)

            results.append({
                "case": case_name,
                "size": size,
                "format": fmt,
                "file": str(input_file.relative_to(data_path)),
                "chars": chars,
                "tokens": tokens,
            })

            print(f"  {case_name:25s} | {size:1s} | {fmt:5s} | {tokens:>6d} tokens | {chars:>6d} chars")

    return results


def main():
    data_dir = Path(__file__).parent / "data"
    if not data_dir.exists():
        print(f"Data directory not found: {data_dir}")
        sys.exit(1)

    print(f"\nScanning: {data_dir}\n")
    print(f"  {'Case':25s} | S | {'Fmt':5s} | {'Tokens':>6s}        | {'Chars':>6s}")
    print(f"  {'-'*25}-+---+-------+----------------+--------")

    results = scan_directory(str(data_dir))

    # Summary
    print(f"\n{'='*60}")
    print(f"Total files: {len(results)}")

    # Group by format
    by_format = {}
    for r in results:
        fmt = r["format"]
        if fmt not in by_format:
            by_format[fmt] = []
        by_format[fmt].append(r["tokens"])

    if by_format:
        print(f"\nAverage tokens by format:")
        json_avg = None
        for fmt in sorted(by_format.keys()):
            avg = sum(by_format[fmt]) / len(by_format[fmt])
            if fmt == "json":
                json_avg = avg
            savings = ""
            if json_avg and fmt != "json":
                pct = (1 - avg / json_avg) * 100
                savings = f"  ({pct:+.1f}% vs JSON)"
            print(f"  {fmt:10s}: {avg:>8.0f}{savings}")

    # Save results
    results_file = Path(__file__).parent / "results" / "token_counts.json"
    results_file.parent.mkdir(exist_ok=True)
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to: {results_file}")


if __name__ == "__main__":
    main()

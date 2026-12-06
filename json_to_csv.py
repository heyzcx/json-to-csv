#!/usr/bin/env python3
"""Convert a JSON array of objects to CSV.

Usage:
    python3 json_to_csv.py data.json            # writes data.csv
    python3 json_to_csv.py data.json out.csv    # writes out.csv
    python3 json_to_csv.py - < data.json        # read stdin, write stdout
    python3 json_to_csv.py data.json --columns id,name,score

Zero dependencies, standard library only. Nested values (lists and dicts)
are flattened to compact JSON strings so every row stays one line.
"""

import argparse
import csv
import json
import sys


def flatten(value):
    """Render a cell value as a plain string for CSV output."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return str(value)


def collect_columns(rows):
    """Union of keys across all rows, in first-seen order."""
    columns = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    return columns


def convert(rows, columns):
    """Turn a list of dicts into a list of CSV rows (header first)."""
    out = [columns]
    for row in rows:
        out.append([flatten(row.get(col)) for col in columns])
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Convert a JSON array of objects to CSV."
    )
    parser.add_argument("input", help="input JSON file, or - for stdin")
    parser.add_argument("output", nargs="?", help="output CSV file (default: stdout or <input>.csv)")
    parser.add_argument("--columns", help="comma-separated column order (default: first-seen key order)")
    args = parser.parse_args(argv)

    if args.input == "-":
        data = json.load(sys.stdin)
    else:
        with open(args.input, encoding="utf-8") as fh:
            data = json.load(fh)

    if isinstance(data, dict):
        # A single object becomes a one-row table.
        data = [data]
    if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
        parser.error("input must be a JSON array of objects (or a single object)")

    columns = args.columns.split(",") if args.columns else collect_columns(data)
    table = convert(data, columns)

    if args.output:
        out_path = args.output
    elif args.input == "-":
        out_path = None
    else:
        out_path = args.input.rsplit(".", 1)[0] + ".csv"

    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerows(table)
        print(f"Wrote {len(data)} rows x {len(columns)} columns to {out_path}", file=sys.stderr)
    else:
        csv.writer(sys.stdout).writerows(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""A .env file diff tool that ignores comments and compares sorted key-value pairs."""

import argparse
import sys
from pathlib import Path


def parse_env(filepath: str) -> dict[str, str]:
    """Parse a .env file, ignoring comments and blank lines."""
    result = {}
    path = Path(filepath)

    if not path.exists():
        print(f"Error: file not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, _, value = line.partition("=")
            result[key.strip()] = value.strip()

    return result


def diff_envs(left_file: str, right_file: str, show_same: bool = False) -> None:
    left = parse_env(left_file)
    right = parse_env(right_file)

    all_keys = sorted(left.keys() | right.keys())

    added = []
    removed = []
    changed = []
    same = []

    for key in all_keys:
        in_left = key in left
        in_right = key in right

        if in_left and in_right:
            if left[key] != right[key]:
                changed.append((key, left[key], right[key]))
            else:
                same.append((key, left[key]))
        elif in_left:
            removed.append((key, left[key]))
        else:
            added.append((key, right[key]))

    if not (added or removed or changed):
        print("✓ No differences found.")
        if show_same and same:
            print("Same:")
            for key, val in same:
                print(f"  = {key}={val}")
        return

    if changed:
        print("Changed:")
        for key, lval, rval in changed:
            print(f"  {key}: {lval} -> {rval}")

    if added:
        print("Only in right file:")
        for key, val in added:
            print(f"  + {key}={val}")

    if removed:
        print("Only in left file:")
        for key, val in removed:
            print(f"  - {key}={val}")

    if show_same and same:
        print("Same:")
        for key, val in same:
            print(f"  = {key}={val}")


def main():
    parser = argparse.ArgumentParser(description="Diff two .env files, ignoring comments.")
    parser.add_argument("left", help="Left .env file")
    parser.add_argument("right", help="Right .env file")
    parser.add_argument("--same", action="store_true", help="Also show keys with identical values")
    args = parser.parse_args()

    diff_envs(args.left, args.right, show_same=args.same)


if __name__ == "__main__":
    main()

"""Tools CLI skeleton."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Build the tools CLI parser."""
    parser = argparse.ArgumentParser(
        prog="minecraft-tools",
        description="Utility CLI skeleton for repository tools.",
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=["convert-data", "generate-sample"],
        help="Utility command to describe.",
    )
    return parser


def main() -> int:
    """Run the tools CLI skeleton."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command:
        print(f"Tool skeleton selected: {args.command}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

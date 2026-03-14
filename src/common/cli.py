"""Project-level CLI skeleton."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Build the top-level CLI parser."""
    parser = argparse.ArgumentParser(
        prog="minecraft-agent",
        description="CLI skeleton for the Minecraft agent project.",
    )
    parser.add_argument(
        "--config",
        default="configs/default.yaml",
        help="Path to the root configuration file.",
    )

    subparsers = parser.add_subparsers(dest="command")

    describe_parser = subparsers.add_parser(
        "describe",
        help="Print the active skeleton modules.",
    )
    describe_parser.add_argument(
        "--module",
        choices=["common", "vision", "language", "fusion", "demo", "tools"],
        help="Optional module filter.",
    )

    return parser


def main() -> int:
    """Run the project CLI skeleton."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "describe":
        if args.module:
            print(f"Skeleton module: {args.module}")
        else:
            print("Skeleton modules: common, vision, language, fusion, demo, tools")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

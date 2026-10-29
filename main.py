"""Command-line interface for synthetic account records."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import sys
from pathlib import Path

from records import generate_records, render_records


def positive_count(value: str) -> int:
    """Parse a positive integer count."""
    try:
        count = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("COUNT must be a positive integer") from exc
    if count < 1:
        raise argparse.ArgumentTypeError("COUNT must be a positive integer")
    return count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate synthetic account records for local fixtures."
    )
    parser.add_argument("count", metavar="COUNT", type=positive_count)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--output", type=Path, help="write output to PATH")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    records = generate_records(args.count)
    rendered = render_records(records, args.format)

    if args.output is None:
        sys.stdout.write(rendered)
        return 0

    try:
        args.output.write_text(rendered, encoding="utf-8")
    except OSError as exc:
        parser.error(f"could not write {args.output}: {exc}")
    return 0


if __name__ == "__main__":
    main()

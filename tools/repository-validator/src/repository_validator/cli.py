"""Command-line foundation for the repository validator."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from . import __version__
from .engine import capabilities, validate
from .models import ValidationRequest
from .reporting import render_console, render_json


class ValidatorArgumentParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        self.print_usage()
        self.exit(64, f"{self.prog}: error: {message}\n")


def _add_format_option(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--format",
        choices=("console", "json"),
        default="console",
        help="output format (default: console)",
    )


def build_parser() -> ValidatorArgumentParser:
    parser = ValidatorArgumentParser(
        prog="repository-validator",
        description="Foundation-only governed repository validator.",
    )
    parser.add_argument("--version", action="version", version=__version__)
    subparsers = parser.add_subparsers(dest="command")

    capability_parser = subparsers.add_parser(
        "capabilities", help="show installed foundation capabilities"
    )
    _add_format_option(capability_parser)

    validate_parser = subparsers.add_parser(
        "validate", help="return a blocked foundation validation result"
    )
    validate_parser.add_argument("path", help="target label; contents are not read")
    validate_parser.add_argument(
        "--deterministic",
        action="store_true",
        default=True,
        help="emit deterministic output (always enabled in Package 1)",
    )
    _add_format_option(validate_parser)
    return parser


def _render_capabilities(output_format: str) -> str:
    data = capabilities()
    if output_format == "json":
        return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)
    lines = [
        f"repository-validator {data['validator_version']}",
        "status: foundation-only",
        "substantive-rules-installed: false",
        "capabilities:",
    ]
    lines.extend(f"- {item}" for item in data["capabilities"])
    lines.append("limitations:")
    lines.extend(f"- {item}" for item in data["limitations"])
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command is None:
            parser.print_help()
            return 0
        if args.command == "capabilities":
            print(_render_capabilities(args.format))
            return 0
        if args.command == "validate":
            request = ValidationRequest(
                targets=(args.path,),
                output_format=args.format,
                deterministic=args.deterministic,
            )
            result = validate(request)
            print(render_json(result) if args.format == "json" else render_console(result))
            return result.exit_code
        parser.error(f"unsupported command: {args.command}")
        return 64
    except Exception:
        print("repository-validator: internal failure.", file=sys.stderr)
        return 3

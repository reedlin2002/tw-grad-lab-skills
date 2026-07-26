#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
import os
import sys

from report_templates import render_find_grad_labs_report


def load_data(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_output(html: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a HTML report for graduate lab discovery")
    parser.add_argument("--input", type=Path, default=Path("examples/find-grad-labs-sample.json"))
    parser.add_argument("--output", type=Path, default=Path("output/find-grad-labs-report.html"))
    parser.add_argument("--open", action="store_true", help="Open the generated report in the default browser")
    args = parser.parse_args()

    data = load_data(args.input)
    html = render_find_grad_labs_report(data)
    write_output(html, args.output)

    print(f"Generated report: {args.output}")

    if args.open:
        if sys.platform.startswith("win"):
            os.startfile(args.output)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            os.system(f"open {args.output}")
        else:
            os.system(f"xdg-open {args.output}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Review comment coverage for Jupyter notebook code cells."""

from __future__ import annotations

import argparse
import io
import json
import sys
import tokenize
from dataclasses import dataclass
from pathlib import Path


DEFAULT_NOTEBOOK_GLOBS = ("AT2/*.ipynb",)
MIN_COMMENT_RATIO = 0.10


@dataclass(frozen=True)
class CellReview:
    path: Path
    cell_number: int
    nonblank_lines: int
    comment_lines: int
    has_comment: bool
    comment_ratio: float
    do_not_modify: bool

    @property
    def ratio_ok(self) -> bool:
        return self.nonblank_lines == 0 or self.comment_ratio >= MIN_COMMENT_RATIO

    @property
    def pass_required(self) -> bool:
        return self.nonblank_lines == 0 or self.has_comment


def source_to_text(source: str | list[str]) -> str:
    if isinstance(source, list):
        return "".join(source)
    return source


def count_comment_lines(source: str) -> int:
    """Count Python comment lines without counting hash characters inside strings."""
    comments: set[int] = set()
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type == tokenize.COMMENT:
                comments.add(token.start[0])
    except tokenize.TokenError:
        for line_number, line in enumerate(source.splitlines(), start=1):
            if line.lstrip().startswith("#"):
                comments.add(line_number)
    return len(comments)


def nonblank_line_count(source: str) -> int:
    return sum(1 for line in source.splitlines() if line.strip())


def review_notebook(path: Path) -> list[CellReview]:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    reviews: list[CellReview] = []

    for index, cell in enumerate(notebook.get("cells", []), start=1):
        if cell.get("cell_type") != "code":
            continue

        source = source_to_text(cell.get("source", ""))
        nonblank_lines = nonblank_line_count(source)
        comment_lines = count_comment_lines(source)
        ratio = comment_lines / nonblank_lines if nonblank_lines else 1.0

        reviews.append(
            CellReview(
                path=path,
                cell_number=index,
                nonblank_lines=nonblank_lines,
                comment_lines=comment_lines,
                has_comment=comment_lines > 0,
                comment_ratio=ratio,
                do_not_modify="DO NOT MODIFY" in source,
            )
        )

    return reviews


def resolve_notebooks(paths: list[str]) -> list[Path]:
    if paths:
        notebooks = [Path(path) for path in paths]
    else:
        notebooks = []
        for pattern in DEFAULT_NOTEBOOK_GLOBS:
            notebooks.extend(Path(".").glob(pattern))

    return sorted(path for path in notebooks if path.suffix == ".ipynb")


def print_report(reviews: list[CellReview]) -> int:
    missing_comments = [review for review in reviews if not review.pass_required]
    low_ratio = [review for review in reviews if not review.ratio_ok]
    required_failures = [review for review in reviews if not review.pass_required]

    total = len(reviews)
    protected = sum(1 for review in reviews if review.do_not_modify)
    print(f"Reviewed {total} code cells across {len({review.path for review in reviews})} notebooks.")
    print(f"Protected DO NOT MODIFY cells: {protected}")
    print(f"Required check, at least one comment: {total - len(required_failures)}/{total} passed")
    print(f"Ideal check, >= {MIN_COMMENT_RATIO:.0%} comment lines: {total - len(low_ratio)}/{total} passed")

    if missing_comments:
        print("\nCells with no comments:")
        for review in missing_comments:
            tag = " DO NOT MODIFY" if review.do_not_modify else ""
            print(
                f"- {review.path}: cell {review.cell_number}"
                f" ({review.nonblank_lines} nonblank lines){tag}"
            )

    if low_ratio:
        print("\nCells below ideal comment ratio:")
        for review in low_ratio:
            tag = " DO NOT MODIFY" if review.do_not_modify else ""
            print(
                f"- {review.path}: cell {review.cell_number}"
                f" ({review.comment_lines}/{review.nonblank_lines} = {review.comment_ratio:.1%}){tag}"
            )

    return 1 if required_failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Review whether notebook code cells include comments."
    )
    parser.add_argument(
        "notebooks",
        nargs="*",
        help="Notebook paths to review. Defaults to AT1/*.ipynb and AT2/*.ipynb.",
    )
    args = parser.parse_args()

    notebooks = resolve_notebooks(args.notebooks)
    if not notebooks:
        print("No notebooks found to review.", file=sys.stderr)
        return 2

    reviews: list[CellReview] = []
    for notebook in notebooks:
        reviews.extend(review_notebook(notebook))

    return print_report(reviews)


if __name__ == "__main__":
    raise SystemExit(main())

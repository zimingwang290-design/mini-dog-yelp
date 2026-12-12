#!/usr/bin/env python3
"""Competition entry generator for mini-dog-yelp."""

import os
from pathlib import Path


def generate_review() -> str:
    return "★★★★☆ Four stars. Roommate keeps throwing the ball away like absolute garbage, but I retrieve it anyway because their panic when I don't brings me joy. Good human overall."


def main() -> None:
    # Generate and validate the dog review entry
    review = generate_review()
    assert len(review) <= 199, f"Review exceeds 199 characters: {len(review)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    entry_file = out_path / "entry.txt"
    entry_file.write_text(review, encoding="utf-8")
    entry_file.chmod(0o644)

    print(f"Entry length: {len(review)}")


if __name__ == "__main__":
    main()

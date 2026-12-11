"""Write the one-line recipe entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "80g oats, 600ml milk, 2 tbsp brown sugar: toast oats 4 min till "
    "popcorn-nutty, simmer 23 min; broil sugar 90 sec to amber glass - "
    "spoon cracks, creme brulee."
)


def check_entry(text):
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    assert text.strip() == text
    return text


def check_ingredients(text):
    head = text.split(":", 1)[0]
    parts = [p.strip() for p in head.split(",")]
    assert len(parts) == 3, parts
    for part in parts:
        assert any(ch.isdigit() for ch in part), part
    banned = ("salt", "pepper", "oil", "butter", "water")
    words = {w.strip(",;:-") for w in text.split()}
    assert not any(word in words for word in banned)
    return parts


def main():
    text = check_entry(ENTRY)
    check_ingredients(text)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

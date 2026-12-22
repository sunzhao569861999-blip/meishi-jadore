"""Validate the generated perfume entry before submission."""

from pathlib import Path


def load_entry(path):
    """Return the entry text, failing clearly when it is missing."""
    entry_path = Path(path)
    if not entry_path.exists():
        raise FileNotFoundError(f"Missing generated entry: {entry_path}")
    return entry_path.read_text(encoding="utf-8").strip()


def check_entry(text):
    """Check that the recipe is complete enough to present."""
    checks = {
        "has_title": bool(text.splitlines()),
        "mentions_notes": "note" in text.lower(),
        "is_substantial": len(text) >= 120,
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Entry failed checks: {', '.join(failed)}")
    return checks


def summarise(text):
    """Return a compact summary for the submission log."""
    words = text.split()
    return {"words": len(words), "characters": len(text)}


if __name__ == "__main__":
    result = check_entry(load_entry("entry.txt"))
    print("Entry validation passed:", result)

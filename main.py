import os
from pathlib import Path

EXCUSE = (
    "Two hours late. Woke up at 7, felt proud, "
    "and went back to sleep as a reward. Online now."
)


def _validate_excuse(text: str) -> None:
    """Ensure the excuse stays under 25 words, single-line, and URL-free."""
    words = text.split()
    if not words or len(words) >= 25:
        raise ValueError(f"Excuse must be 1-24 words, got {len(words)}")
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must be a single line")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Excuse must not contain URLs")


def main() -> int:
    _validate_excuse(EXCUSE)
    print(EXCUSE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    try:
        if output_path.parent.is_dir():
            output_path.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

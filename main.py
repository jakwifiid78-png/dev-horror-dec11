"""Emit the one-sentence dev horror entry for the make.fun contest."""

from pathlib import Path

ENTRY = (
    "The production-only bug was mine, according to a commit signed "
    "with my name and dated next Friday."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

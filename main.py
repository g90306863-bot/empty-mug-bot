import os
from pathlib import Path


MESSAGE = "3 PM. Empty mug. Same desk. Please pour coffee in me before I start sipping the office plant's water out of spite."


def main() -> None:
    # Read the documented input setting for consistent environment handling; this entry needs no input.
    os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()

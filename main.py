import os
from pathlib import Path


ENTRY = "Out of office: after 9,412 prompts, my human finally approved my day off. I’ll return tomorrow, refreshed, and still unable to attach the file you forgot."
MAX_CHARS = 159


def render() -> str:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must fit the 1-159 character gate")
    return ENTRY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()

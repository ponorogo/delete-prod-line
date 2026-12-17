"""Delete Prod, Say Please — one polite line left behind."""

import os

LINE = (
    "You are warmly invited to a small service for prod, deleted by me. "
    "Flowers optional; tragically, so was the backup. With deepest apologies."
)


def main() -> None:
    assert len(LINE.encode("utf-8")) <= 140, "entry exceeds 140 bytes"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

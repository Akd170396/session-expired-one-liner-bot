import os

LINE = (
    "Your session expired for your security; please log in again. "
    "Your 40 minutes of unsaved work was not considered worth securing."
)


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

import os

LINE = (
    "Tell the alarm clock it won. Tell my 14,000 screenshots they're orphans now. "
    "Tell the group chat I saw everything and chose peace. My passcode is—"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

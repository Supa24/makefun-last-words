import os

LINE = (
    "Tell the alarm clock it won. Tell my 14,000 screenshots they're orphans now. "
    "Tell the group chat I saw everything and chose peace. My passcode is—"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

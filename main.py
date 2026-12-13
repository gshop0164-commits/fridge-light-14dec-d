import os

LINE = (
    "That's your wife's tiramisu at 3 a.m., and 'my dream sent me' "
    "won't save you — blame the cat at breakfast; "
    "even I know cats don't use the good fork."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

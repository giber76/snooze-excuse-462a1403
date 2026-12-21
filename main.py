import os

LINE = (
    "Five more minutes, please — I just dreamed I got up, showered, "
    "commuted, and sat through a meeting, and I'm not clocking in twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

LINE = (
    "Five more minutes, please — I just dreamed I got up, showered, "
    "commuted, and sat through a meeting, and I'm not clocking in twice."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

LINE = "JavaScript: the only language where sorting [10, 9, 80] gives [10, 80, 9] and the language just shrugs in alphabetical confidence."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

import os

PATH = "/output/entry.txt"
TEXT = "Nobody move: Dad's been typing for 9 minutes, and Mom's read all 214 messages. Twice."


def main():
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

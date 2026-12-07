"""Contest entry for "Your Cat's Name and Why It's Called That: One Line".

One line of plain text, at most 280 characters: the cat's name and the
real reason behind it — a chairman, a board, and motions carried by nap.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Chairman Meow — he sits on the board (the ironing board), and every motion is carried because he falls asleep on it and nobody dares move him."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()

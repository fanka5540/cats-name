"""Contest entry for "Your Cat's Name and Why It's Called That" (upgrade).

One line of plain text, at most 280 characters: the cat's name and the
real reason behind it. The upgrade trades the boardroom pun of the
first version for a name with a whole arrival story inside it - she
showed up the week the refund letter came and never contributed since.
The name stuck because every part of it stayed true for years.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Tax Fraud - she appeared in our garden the week the refund letter came, contributes nothing, costs us money, and somehow the whole household protects her."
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

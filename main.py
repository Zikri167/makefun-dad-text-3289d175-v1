"""Text From Dad entry: one dad text, written to the output file."""

import os

# Gate winner, sharpened: "again" gives the nag a history, which is
# where the dad-ness lives. Three flat sentences, no warm-up, one text.
TEXT = "Your mom says I never text. This is me texting. Also you left the garage door open again."


def main():
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

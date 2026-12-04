import os

# One sales line, written to /output/entry.txt.

ENTRY = (
    "Treadmill, $299, for the cheetah who wants to train without "
    "leaving the shade: all of the running, none of the arriving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "I've held your ornaments, blinking lights and crooked star since "
    "December 1st, watered twice, climbed by the cat — merry Christmas, "
    "apparently I'm not a tree, I'm staff."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

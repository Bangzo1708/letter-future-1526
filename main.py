import os

LETTER = """Dear future me,

Remember the night I photographed my twelve words so I would never lose them? I went to sleep feeling clever: $412, three months of saving, safe in my wallet. By 6:03 a.m. it was $0.00. The backup I trusted was the door I had left open.

Now those words live only on paper, in two places, never on a screen. If a shortcut ever feels clever again, remember that morning: clever is not safe.

— Past you
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()

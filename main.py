import os

STORY = (
    "I kept my brother's secret through his whole trial, even on the stand; "
    "the day he walked free, a reporter asked how, and he pointed at me: "
    "'Ask my alibi.'"
)


def write_story(path):
    if not 1 <= len(STORY) <= 240:
        raise ValueError("story must be 1 to 240 characters")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(STORY + "\n")


def main():
    write_story("/output/entry.txt")


if __name__ == "__main__":
    main()

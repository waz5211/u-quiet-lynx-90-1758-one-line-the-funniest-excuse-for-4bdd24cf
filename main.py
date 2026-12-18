import os

LINE = (
    "Sorry I'm late — my Roomba unionized overnight, barricaded the hallway, "
    "and refused to dock without longer charging breaks."
)


def main() -> None:
    output_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

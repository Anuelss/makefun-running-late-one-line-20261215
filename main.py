"""Write one short late excuse to /output/entry.txt."""

import os


ENTRY = (
    "Sorry I'm late — my neighbor's goat stole my jacket, wore it better, "
    "and demanded snacks for its return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

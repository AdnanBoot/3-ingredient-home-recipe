from pathlib import Path

RECIPE = (
    "Brown salted butter 3 min until foaming amber, then toss off-heat "
    "with steaming spaghetti and finely grated Parmesan for glossy, toasted-hazelnut pasta."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

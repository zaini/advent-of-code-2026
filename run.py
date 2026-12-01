import argparse
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).parent

TEMPLATE = """def part1(data: str):
    ...


def part2(data: str):
    ...
"""


def main():
    parser = argparse.ArgumentParser(description="Run an Advent of Code day")
    parser.add_argument("day", type=int)
    parser.add_argument("-e", "--example", action="store_true", help="use inputs/NN.example.txt")
    args = parser.parse_args()

    name = f"{args.day:02}"
    day_file = ROOT / "days" / f"day{name}.py"
    if not day_file.exists():
        day_file.parent.mkdir(exist_ok=True)
        day_file.write_text(TEMPLATE)
        print(f"created {day_file.relative_to(ROOT)}")
        return

    input_file = ROOT / "inputs" / f"{name}{'.example' if args.example else ''}.txt"
    if not input_file.exists():
        sys.exit(f"missing {input_file.relative_to(ROOT)}")

    data = input_file.read_text().rstrip("\n")
    module = importlib.import_module(f"days.day{name}")
    print(f"part1: {module.part1(data)}")
    print(f"part2: {module.part2(data)}")


if __name__ == "__main__":
    main()

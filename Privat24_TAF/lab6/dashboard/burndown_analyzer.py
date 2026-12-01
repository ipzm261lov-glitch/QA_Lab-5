import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("defect_burndown.json")


def main():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    print("\nPRIVAT24 TAF — DEFECT BURN-DOWN")
    print("=" * 65)
    print(f"{'Iteration':<15}{'Found':<15}{'Closed':<15}{'Remaining':<15}")
    print("-" * 65)

    for iteration in data["iterations"]:
        found = iteration["found_cumulative"]
        closed = iteration["closed_cumulative"]
        remaining = found - closed

        print(
            f"{iteration['name']:<15}"
            f"{found:<15}"
            f"{closed:<15}"
            f"{remaining:<15}"
        )

    print("=" * 65)
    print(data.get("note", ""))


if __name__ == "__main__":
    main()

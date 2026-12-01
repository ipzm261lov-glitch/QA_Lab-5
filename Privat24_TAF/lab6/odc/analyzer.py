import json
from pathlib import Path
from collections import Counter


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "defects.json"


def load_defects():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        return json.load(file)["defects"]


def analyze_defects(defects):
    triggers = Counter(item["trigger"] for item in defects)
    types = Counter(item["type"] for item in defects)
    statuses = Counter(item["status"] for item in defects)

    return {
        "total": len(defects),
        "triggers": triggers,
        "types": types,
        "statuses": statuses,
    }


def print_distribution(title, distribution, total):
    print(f"\n{title}")
    print("-" * 45)

    for name, count in sorted(distribution.items()):
        percent = count / total * 100 if total else 0
        print(f"{name:<25} {count:>3} ({percent:>5.1f}%)")


def main():
    defects = load_defects()
    result = analyze_defects(defects)

    print("PRIVAT24 TAF — ODC DEFECT ANALYSIS")
    print("=" * 45)
    print(f"Total defects: {result['total']}")

    print_distribution("DEFECT TRIGGER", result["triggers"], result["total"])
    print_distribution("DEFECT TYPE", result["types"], result["total"])
    print_distribution("DEFECT STATUS", result["statuses"], result["total"])

    print("\nDEFECT REGISTER")
    print("-" * 75)

    for defect in defects:
        print(
            f"{defect['id']:<7} "
            f"{defect['trigger']:<20} "
            f"{defect['type']:<12} "
            f"{defect['status']}"
        )


if __name__ == "__main__":
    main()

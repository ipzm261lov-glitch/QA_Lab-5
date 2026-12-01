import json
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "costs.json"


def load_data():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def analyze_costs(data):
    results = []

    for category in data["categories"]:
        total = sum(item["cost"] for item in category["items"])

        results.append({
            "name": category["name"],
            "cost": total,
            "items": category["items"]
        })

    grand_total = sum(item["cost"] for item in results)

    for item in results:
        item["percentage"] = (
            round(item["cost"] / grand_total * 100, 2)
            if grand_total else 0
        )

    return results, grand_total


def main():
    data = load_data()
    results, grand_total = analyze_costs(data)

    print("PRIVAT24 TAF — COST OF QUALITY ANALYSIS")
    print("=" * 65)

    for category in results:
        print(f"\n{category['name']}")
        print("-" * 65)

        for item in category["items"]:
            print(f"  {item['description']:<48} {item['cost']:>8,.2f}")

        print(
            f"  SUBTOTAL: {category['cost']:,.2f} "
            f"({category['percentage']:.2f}%)"
        )

    print("\n" + "=" * 65)
    print(f"TOTAL CoQ: {grand_total:,.2f} {data['currency']}")
    print("\nCATEGORY DISTRIBUTION")
    print("-" * 65)

    for category in results:
        print(
            f"{category['name']:<22} "
            f"{category['percentage']:>6.2f}%"
        )

    print("\nNote:", data["note"])


if __name__ == "__main__":
    main()

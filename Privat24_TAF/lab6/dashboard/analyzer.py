import json
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "dashboard.json"


def load_dashboard():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def show_status(name, status):
    indicators = {
        "GREEN": "[GREEN]",
        "AMBER": "[AMBER]",
        "RED": "[RED]"
    }
    print(f"{name:<25} {indicators.get(status, '[UNKNOWN]')}")


def main():
    data = load_dashboard()

    scope = data["scope"]
    testing = data["testing"]
    defects = data["defects"]
    risks = data["risks"]
    schedule = data["schedule"]
    statuses = data["dashboard_status"]

    print("=" * 65)
    print(data["project"])
    print(f"Executive Dashboard — {data['iteration']}")
    print("=" * 65)

    print("\nRAG STATUS")
    print("-" * 65)

    show_status("Scope Coverage", statuses["scope_coverage"])
    show_status("Defect Status", statuses["defect_status"])
    show_status("Schedule & Risks", statuses["schedule_and_risks"])

    print("\nKEY PERFORMANCE INDICATORS")
    print("-" * 65)

    print(
        f"Requirements coverage: "
        f"{scope['requirements_covered']}/{scope['requirements_total']} "
        f"({scope['requirements_covered'] / scope['requirements_total'] * 100:.1f}%)"
    )

    print(
        f"Test execution: "
        f"{testing['tests_executed']}/{testing['tests_planned']}"
    )

    print(f"Passed tests: {testing['tests_passed']}")
    print(f"Failed tests: {testing['tests_failed']}")
    print(f"Pass rate: {testing['pass_rate']:.2f}%")

    print("\nDEFECT STATUS")
    print("-" * 65)
    print(f"Total defects: {defects['total']}")
    print(f"Closed: {defects['closed']}")
    print(f"Open: {defects['open']}")
    print(f"Escaped: {defects['escaped']}")

    print("\nRISK COVERAGE")
    print("-" * 65)
    print(
        f"Covered risks: {risks['covered']}/{risks['total']} "
        f"({risks['coverage']:.2f}%)"
    )

    print("\nSCHEDULE")
    print("-" * 65)
    print(
        f"Completed iterations: "
        f"{schedule['iterations_completed']}/{schedule['iterations_planned']}"
    )

    print("\nFINAL RECOMMENDATION")
    print("-" * 65)
    print(data["recommendation"])

    print("\nNOTE")
    print(data["note"])
    print("=" * 65)


if __name__ == "__main__":
    main()

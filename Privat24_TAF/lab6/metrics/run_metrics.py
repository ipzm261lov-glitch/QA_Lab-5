import json
from pathlib import Path

from calculator import calculate_iteration


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "iterations.json"


def main():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        data = json.load(file)

    print("\nPRIVAT24 TAF — LAB 6 METRICS")
    print("=" * 95)

    headers = [
        "Iteration", "Req. Cov.", "Risk Cov.", "Defect Density",
        "DDP", "DRE", "Execution", "Pass Rate"
    ]

    print(
        f"{headers[0]:<12}{headers[1]:<12}{headers[2]:<12}"
        f"{headers[3]:<17}{headers[4]:<10}{headers[5]:<10}"
        f"{headers[6]:<12}{headers[7]:<10}"
    )
    print("-" * 95)

    for iteration in data["iterations"]:
        metrics = calculate_iteration(iteration)

        print(
            f"{iteration['name']:<12}"
            f"{metrics['requirements_coverage']:<12.2f}"
            f"{metrics['risk_coverage']:<12.2f}"
            f"{metrics['defect_density']:<17.2f}"
            f"{metrics['ddp']:<10.2f}"
            f"{metrics['dre']:<10.2f}"
            f"{metrics['test_execution_rate']:<12.2f}"
            f"{metrics['pass_rate']:<10.2f}"
        )

    print("=" * 95)
    print("Note: KLOC = 1.2 is an educational assumption, not a measured value.")


if __name__ == "__main__":
    main()

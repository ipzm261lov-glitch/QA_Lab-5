import json
from pathlib import Path


BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "analysis.json"


def load_analyses():
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        return json.load(file)["analyses"]


def print_analysis(analysis):
    print("\n" + "=" * 75)
    print(f"DEFECT: {analysis['defect_id']}")
    print(analysis["title"])
    print(f"Method: {analysis['method']}")
    print("-" * 75)

    for index, why in enumerate(analysis["whys"], start=1):
        print(f"{index}. {why}\n")

    print("\nROOT CAUSE:")
    print(analysis["root_cause"])

    print("\nCORRECTIVE ACTION:")
    print(analysis["corrective_action"])

    print("\nPREVENTIVE ACTION:")
    print(analysis["preventive_action"])


def main():
    analyses = load_analyses()

    print("PRIVAT24 TAF — ROOT CAUSE ANALYSIS")
    print(f"Analyzed defects: {len(analyses)}")

    for analysis in analyses:
        print_analysis(analysis)

    print("\n" + "=" * 75)
    print("RCA ANALYSIS COMPLETED")


if __name__ == "__main__":
    main()
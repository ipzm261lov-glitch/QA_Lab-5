import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("residual_risks.json")


def get_risk_level(score):
    if score <= 4:
        return "LOW"
    if score <= 9:
        return "MODERATE"
    if score <= 16:
        return "HIGH"
    return "CRITICAL"


def main():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    print("\nPRIVAT24 TAF — RESIDUAL RISK ANALYSIS")
    print("=" * 75)

    for risk in data["risks"]:
        probability = risk["probability"]
        impact = risk["impact"]
        score = probability * impact
        level = get_risk_level(score)

        print(f"\nRisk ID: {risk['id']}")
        print(f"Description: {risk['description']}")
        print(f"Probability: {probability}")
        print(f"Impact: {impact}")
        print(f"Risk Score: {score}")
        print(f"Risk Level: {level}")
        print(f"Mitigation: {risk['mitigation']}")

    print("\n" + "=" * 75)
    print("RECOMMENDATION: CONDITIONAL GO")
    print(data.get("note", ""))


if __name__ == "__main__":
    main()

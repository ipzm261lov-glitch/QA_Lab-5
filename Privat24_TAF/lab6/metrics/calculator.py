def percentage(numerator: int, denominator: int) -> float:
    if denominator == 0:
        return 0.0
    return round(numerator / denominator * 100, 2)


def requirements_coverage(covered: int, total: int) -> float:
    return percentage(covered, total)


def risk_coverage(covered: int, total: int) -> float:
    return percentage(covered, total)


def defect_density(new_defects: int, kloc: float) -> float:
    if kloc <= 0:
        raise ValueError("KLOC must be greater than zero")
    return round(new_defects / kloc, 2)


def defect_detection_percentage(pre_release: int, all_known: int) -> float:
    return percentage(pre_release, all_known)


def defect_removal_efficiency(fixed_and_retested: int, pre_release: int) -> float:
    return percentage(fixed_and_retested, pre_release)


def test_execution_rate(executed: int, planned: int) -> float:
    return percentage(executed, planned)


def pass_rate(passed: int, executed: int) -> float:
    return percentage(passed, executed)


def calculate_iteration(data: dict) -> dict:
    return {
        "requirements_coverage": requirements_coverage(
            data["requirements_covered"], data["requirements_total"]
        ),
        "risk_coverage": risk_coverage(
            data["risks_covered"], data["risks_total"]
        ),
        "defect_density": defect_density(
            data["new_defects"], data["kloc"]
        ),
        "ddp": defect_detection_percentage(
            data["pre_release_defects"], data["all_known_defects"]
        ),
        "dre": defect_removal_efficiency(
            data["fixed_and_retested"], data["pre_release_defects"]
        ),
        "test_execution_rate": test_execution_rate(
            data["tests_executed"], data["tests_planned"]
        ),
        "pass_rate": pass_rate(
            data["tests_passed"], data["tests_executed"]
        ),
    }

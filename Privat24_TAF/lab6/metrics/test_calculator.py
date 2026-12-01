from calculator import calculate_iteration


def test_iteration_3_metrics():
    data = {
        "requirements_covered": 8,
        "requirements_total": 8,
        "risks_covered": 6,
        "risks_total": 6,
        "new_defects": 2,
        "kloc": 1.2,
        "pre_release_defects": 9,
        "all_known_defects": 10,
        "fixed_and_retested": 8,
        "tests_executed": 16,
        "tests_planned": 16,
        "tests_passed": 14,
    }

    result = calculate_iteration(data)

    assert result["requirements_coverage"] == 100.0
    assert result["risk_coverage"] == 100.0
    assert result["defect_density"] == 1.67
    assert result["ddp"] == 90.0
    assert result["dre"] == 88.89
    assert result["test_execution_rate"] == 100.0
    assert result["pass_rate"] == 87.5
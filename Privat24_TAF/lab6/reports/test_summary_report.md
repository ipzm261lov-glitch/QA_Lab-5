# TEST SUMMARY REPORT

## Privat24 TAF — Lab 6

**Project:** Privat24 Simulator / Privat24 TAF  
**Report date:** 01.12.2026  
**Testing approach:** Functional and automated testing  
**Automation tools:** Python, Selenium WebDriver, Pytest  
**Architecture:** gTAA, Page Object Model  
**Iterations:** 3  
**Requirements in scope:** 8  

---

## 1. Executive Summary

This report summarizes the testing activities and quality assessment
for the educational Privat24 TAF project.

The assessment combines the existing Lab 5 automated test results
with an illustrative three-iteration quality management model developed
for Lab 6.

The Lab 5 baseline execution confirmed 3 passed automated tests.
The Lab 6 analytical model uses 16 planned and executed tests,
of which 14 passed and 2 failed.

The modeled pass rate is 87.5%, which is below the target value of 90%.

The overall recommendation is CONDITIONAL GO.
The recommendation indicates that further verification and corrective
actions are required before an unconditional release decision.

All illustrative metrics, defect records, financial estimates and risk
scores in this report are educational assumptions. They are not verified
production measurements or evidence of actual defects in Privat24.

## 2. Test Variances

The following deviations were identified in the educational assessment model:

| Criterion | Target | Actual | Variance |
|---|---:|---:|---:|
| Requirements Coverage | 100% | 100% | 0 pp |
| Test Execution Rate | 100% | 100% | 0 pp |
| Test Pass Rate | >= 90% | 87.5% | -2.5 pp |
| Risk Coverage | 100% | 100% | 0 pp |
| Pre-release Defect Closure | 100% | 88.9% | -11.1 pp |
| Escaped Defects | 0 | 1 | +1 |

The main deviations are the pass rate below the target,
incomplete pre-release defect closure and one modeled escaped defect.

The severity of the open duplicate-submission issue has not been confirmed.
Therefore, the criterion concerning the absence of open critical defects
cannot be considered verified.

## 3. Assessment of Quality

The assessment is based on the following indicators:

- Requirements Coverage: 100%.
- Risk Coverage: 100%.
- Test Execution Rate: 100%.
- Test Pass Rate: 87.5%.
- Defect Detection Percentage (DDP): 90%.
- Defect Removal Efficiency (DRE): 88.89%.
- Defect Density in iteration I3: 1.67 defects/KLOC.

The ODC model contains 10 illustrative defect records:
8 Closed, 1 Open and 1 Escaped.

The ODC classification provides distributions by Trigger and Type.
Root Cause Analysis was performed for two modeled defects.

The Cost of Quality model estimates total costs at 9,000 UAH:
Prevention, Appraisal, Internal Failure and External Failure.

The quality assessment indicates good requirements and risk coverage,
but the pass rate and defect closure results do not satisfy all exit criteria.

## 4. Residual Risks

The residual risk assessment uses the formula:

Risk Score = Probability x Impact

Both Probability and Impact are evaluated on a scale from 1 to 5.

| Risk ID | Description | P | I | Score | Level |
|---|---|---:|---:|---:|---|
| D-09 | Potential duplicate transfer submission | 3 | 4 | 12 | HIGH |
| D-10 | Incorrect operation state display | 2 | 3 | 6 | MODERATE |
| R-07 | Uncertainty about D-09 severity | 3 | 3 | 9 | MODERATE |

The probability and impact values are expert educational estimates.

Recommended actions:

- D-09: implement duplicate submission protection and verify it with automated tests.
- D-10: verify operation state transitions and add regression tests.
- R-07: perform impact analysis and confirm the severity of the issue.

## 5. Metrics Summary

The three-iteration educational model demonstrates the following trends:

- Requirements Coverage increased from 62.5% to 100%.
- Risk Coverage increased from 50% to 100%.
- Defect Detection Percentage increased from 80% to 90%.
- Defect Removal Efficiency increased from 75% to 88.89%.
- Test Execution Rate increased from 75% to 100%.

The defect burn-down model shows 10 cumulative defects found
and 8 cumulative defects closed by iteration I3.

Two defects remain outside the Closed category in the simplified
burn-down calculation.

The metrics are illustrative and should not be interpreted as
historical measurements of the actual application.

## 6. Evaluations and Recommendations

The overall testing assessment is CONDITIONAL GO.

The recommendation is based on the following observations:

1. All modeled functional requirements are covered.
2. All planned tests have been executed in the educational model.
3. The pass rate of 87.5% does not meet the target of 90%.
4. The modeled defect register contains one Open and one Escaped record.
5. The severity of the open duplicate-submission issue requires confirmation.
6. Residual risks require additional analysis and mitigation.

Recommended next steps:

- Investigate and resolve the two failed test cases.
- Verify the duplicate transfer submission scenario.
- Analyze and confirm the severity of the open issue.
- Verify the escaped defect and add regression coverage.
- Repeat the affected tests after corrective actions.
- Recalculate quality metrics and residual risks.
- Update this report before making an unconditional release decision.

---

## Conclusion

The Lab 6 activities provide an integrated educational example
of software testing metrics, defect classification, root cause analysis,
Cost of Quality assessment, dashboard reporting and residual risk evaluation.

The results support a CONDITIONAL GO recommendation.
An unconditional GO decision should only be considered after
the identified deviations and residual risks have been addressed.

The report distinguishes the actual Lab 5 baseline result
(3 passed automated tests) from the illustrative Lab 6 analytical model.

### 7.10. Recorded Results of the Final Verification

The final verification was performed after completing the implementation of all Lab 6 analytical modules.

The following results were recorded:

| Module | Observed result |
|---|---|
| Metrics | All three iterations calculated successfully |
| Metrics Calculator Tests | 1 passed |
| ODC Analysis | 10 modeled defects classified |
| Root Cause Analysis | 2 analyses completed using the 5 Why method |
| Cost of Quality | Total estimated CoQ: 9,000 UAH |
| Executive Dashboard | CONDITIONAL GO; 8/8 requirements; 16/16 tests executed; 14 passed; 2 failed |
| Risk Coverage | 6/6 risks covered (100%) |
| Defect Burn-down | I1: 2 remaining; I2: 2 remaining; I3: 2 remaining |
| Residual Risk Analysis | 1 HIGH and 2 MODERATE risks identified |
| Lab 5 Regression Tests | 3 passed in 29.64 seconds |

All seven Lab 6 analytical modules completed execution without errors.

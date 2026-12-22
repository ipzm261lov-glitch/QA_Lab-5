warning: in the working copy of 'Privat24_TAF/lab6/reports/test_summary_report.md', LF will be replaced by CRLF the next time Git touches it
[1mdiff --git a/Privat24_TAF/lab6/reports/test_summary_report.md b/Privat24_TAF/lab6/reports/test_summary_report.md[m
[1mindex 4ba70ff..423dc46 100644[m
[1m--- a/Privat24_TAF/lab6/reports/test_summary_report.md[m
[1m+++ b/Privat24_TAF/lab6/reports/test_summary_report.md[m
[36m@@ -160,21 +160,40 @@[m [mThe report distinguishes the actual Lab 5 baseline result[m
 [m
 ### 7.10. Recorded Results of the Final Verification[m
 [m
[31m-The following results were recorded during the control execution:[m
[32m+[m[32mThe final verification was performed after completing the implementation of all Lab 6 analytical modules.[m
[32m+[m
[32m+[m[32mThe following results were recorded:[m
 [m
 | Module | Observed result |[m
 |---|---|[m
[32m+[m[32m| Metrics | All three iterations calculated successfully |[m
[32m+[m[32m| Metrics Calculator Tests | 1 passed |[m
[32m+[m[32m| ODC Analysis | 10 modeled defects classified |[m
[32m+[m[32m| Root Cause Analysis | 2 analyses completed using the 5 Why method |[m
 | Cost of Quality | Total estimated CoQ: 9,000 UAH |[m
 | Executive Dashboard | CONDITIONAL GO; 8/8 requirements; 16/16 tests executed; 14 passed; 2 failed |[m
[32m+[m[32m| Risk Coverage | 6/6 risks covered (100%) |[m
 | Defect Burn-down | I1: 2 remaining; I2: 2 remaining; I3: 2 remaining |[m
[31m-| Lab 5 Regression Tests | 3 passed in 29.92 seconds |[m
[32m+[m[32m| Residual Risk Analysis | 1 HIGH and 2 MODERATE risks identified |[m
[32m+[m[32m| Lab 5 Regression Tests | 3 passed in 29.64 seconds |[m
[32m+[m
[32m+[m[32mAll seven Lab 6 analytical modules completed execution without errors.[m
[32m+[m
[32m+[m[32mThe metrics calculator test completed successfully:[m
[32m+[m
[32m+[m[32m- 1 test collected;[m
[32m+[m[32m- 1 test passed;[m
[32m+[m[32m- execution time: 0.43 seconds.[m
[32m+[m
[32m+[m[32mThe final Lab 5 regression run also completed successfully:[m
[32m+[m
[32m+[m[32m- Account balance test — PASSED;[m
[32m+[m[32m- Successful login test — PASSED;[m
[32m+[m[32m- Invalid login test — PASSED;[m
[32m+[m[32m- Total: 3 passed in 29.64 seconds.[m
 [m
[31m-Verification note:[m
[32m+[m[32mDuring the final verification, the Executive Dashboard correctly displayed the RISK COVERAGE section (6/6, 100%) and the educational-model disclaimer. No missing output fields were observed.[m
 [m
[31m-During the Executive Dashboard execution, the RISK COVERAGE[m
[31m-and NOTE sections displayed no values. These output fields[m
[31m-require additional inspection before the dashboard can be[m
[31m-considered fully verified.[m
[32m+[m[32mThe Lab 6 analytical results remain illustrative educational data and should not be interpreted as verified production measurements of the actual Privat24 application. Cost of Quality values are estimates rather than actual project expenses.[m
 [m
[31m-The recorded Cost of Quality values are educational estimates,[m
[31m-not actual project expenses.[m
[32m+[m[32mThe final recommendation remains CONDITIONAL GO because the educational quality model does not satisfy all defined exit criteria.[m

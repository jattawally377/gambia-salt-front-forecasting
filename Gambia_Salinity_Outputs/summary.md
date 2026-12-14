# Summary: River Gambia salinity forecasting, Phases 1 to 9

Status: development period results only. Neither test set was scored. Exploratory and trend results are provisional.
Updated 12 November 2026 with the Banjul drift sensitivity run (Steps 23b and 24b) and the year type decisions (Step 26), and 13 November 2026 with the temperature decision (Steps 6.10 and 24c).

## What was done
1. Inputs and environment: 801,145 sensor rows, packages and seeds recorded.
2. Quality control and target: PSS-78 salinity, 8,608 station days, 7,645 targets after the part A decisions of 11 November, station_day_target.csv.
3. Drivers: daily table of GloFAS discharge, CHIRPS basin rainfall, ERA5-Land evaporation, temperature and wind, EOT20 tide, 1981 to 2026.
4. Exploratory and trend analysis: seasonal cycle, 0.5 and 5 psu fronts, trend tests, development period only.
5. Features: 35 features, 26,428 rows over 4 leads, timestamp audit passed.
6. Split and baselines: two walk forward folds, three baselines.
7. Linear models: multiple linear regression and DLinear.
8. Tree based models: random forest and XGBoost.
9. Comparison on the validation folds.

## Key numbers
Pooled RMSE on common rows, mean of five seeds. Skill is against damped persistence, the strongest baseline at every lead.

| Lead | Damped persistence | MLR | DLinear | Random forest | XGBoost |
|---|---|---|---|---|---|
| 1 | 0.3684 | 0.4349 (-0.18) | 0.4489 (-0.22) | 0.3987 (-0.08) | 0.4035 (-0.10) |
| 7 | 1.3037 | 1.4081 (-0.08) | 1.3546 (-0.04) | 1.3076 (-0.00) | 1.1888 (0.09) |
| 14 | 1.8723 | 2.1175 (-0.13) | 1.9887 (-0.06) | 1.8138 (0.03) | 1.5919 (0.15) |
| 30 | 2.5584 | 3.0117 (-0.18) | 2.9808 (-0.17) | 2.4076 (0.06) | 2.3000 (0.10) |

Skill is 1 minus the ratio of RMSEs. The MSE based skill and the scores without flat water level days are in skill_formulas_and_flat_day_sensitivity.csv.

- XGBoost beats the baseline by more than the seed range at leads 7, 14 and 30. Random forest does so at leads 14 and 30, but not once the Banjul drift days are put back (Steps 23b and 24b). No model beats it at lead 1.
- The XGBoost gain comes mainly from Ballingho and Kaur. No model beats its station's best baseline at Kuntaur, Bansang or Tendaba.
- Fronts, adjacent station brackets only: 0.5 psu reaches 266.8 to 299.7 km and travels 43.8 to 191.0 km a year (2014/15 is partial). 5 psu reaches 223.4 to 238.1 km and travels 77.3 to 188.1 km. Trend tests are indeterminate.
- Banjul drift sensitivity: with the 86 excluded days put back, flagged, and every model refitted with its tuned settings (not retuned), the baselines do not change and XGBoost still beats damped persistence at leads 7, 14 and 30 (skill 0.075, 0.126 and 0.126). Random forest no longer does at any lead. The main run keeps the exclusion. Results are in sensitivity_banjul_drift_scores.csv.
- Year types, with mean discharge (m3/s) and percentile in 1981/82 to 2012/13: 2014/15 dry (59.1, 0.0), 2015/16 normal (185.2, 59.4), 2016/17 normal (186.9, 59.4), 2017/18 normal at the dry edge of normal (140.9, 37.5), 2018/19 wet (296.1, 96.9), 2019/20 normal (197.1, 59.4). Both validation years are normal, so dry year skill is untested.
- Test set 1 has no dry year, and 48 of its 670 days have discharge above the development maximum of 1,243.4 m3/s. When it is scored it will be reported by year and by season as well as pooled.

## Choices for approval
Most were approved during the work. Those made overnight and still awaiting approval:
- Tree count range for random forest cut to 100 to 200 after a runtime disconnect.
- XGBoost and random forest search ranges.
- Real difference between two models: larger than the bigger of their two seed ranges.

## Decided on 12 November
- Year type rule and thresholds kept. 2017/18 is described as at the dry edge of normal.
- Banjul drift episode stays excluded in the main run. Its effect is measured in Steps 23b and 24b.
- gsw, optuna and pymannkendall pinned to 3.6.23, 5.0.0 and 1.4.3 in the setup and restore cells.
- Test set 1 will be reported by year and by season as well as pooled.

## Decided on 13 November
- Temperature: 35 °C, the upper limit of PSS-78, stays the only temperature limit. No 32 °C limit is added. Evidence: the PSS-78 range; DWR's chief hydrologist attributes the extreme temperature values to sensor malfunction (personal communication); Step 6.10 finds 60 target days between 32 and 35 °C (0.78 percent, all development, none in test set 1), whose salinity changes by at most 0.143 psu at 32 °C and crosses no threshold.
- The 60 days are flagged in station_day_target.csv as flag_temp_32_35. No value changed, and no feature or model reads the column.
- Sensitivity (Step 24c): leaving the 60 days out of training changes 2 of 16 pooled model scores beyond the seed range, both small (multiple linear regression at leads 14 and 30), and every conclusion stays: XGBoost beats damped persistence at leads 7, 14 and 30, random forest at leads 14 and 30. Results are in sensitivity_temp_32_35_scores.csv.
- Decisions are labelled "Author's decision" in the notebook and the reports.

## Deviations and open issues
See the PDF report Adjustments_Report.pdf, which lists every deviation, choice and open issue.

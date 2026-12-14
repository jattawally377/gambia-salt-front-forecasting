# Dissertation figures index

Folder: /content/drive/MyDrive/Gambia_Salinity_Outputs/dissertation_figures. Each figure is saved as PNG (300 dpi) and SVG, named by its figure number. Each figure has its own cell at the end of the section that produced its data, with its full plotting code inside one function, and is displayed there. Drawn from saved files only; no score recomputed. The only refit is the frozen XGBoost for the SHAP rows of Figures 4.13 and 4.14, checked against its frozen validation forecasts (xgb_refit_reproduction_check.csv).

Value labels: every line point has a marker and its value, every bar its value and every stacked segment its share (skill and F1 two decimals, km and psu one decimal, percentages whole). Labels are placed by a routine that never lets a label touch another label, a line, a marker or a legend; each figure's check is in spot_checks.csv. Where labels would overlap, the key models are labelled at every point and the others at their last point only (in a column right of the lines, with the model name). No value labels on the heatmaps, the beeswarm or the dependence plot; the heatmaps keep the value printed in each cell.


## Figure 3.1: fig_3_1_readings_by_station
- Question: Data: how much sensor record each station has
- Message: Ballingho, Kaur and Kuntaur hold most of the 801,145 readings; Banjul Harbour and Basse very few.
- Chart: Horizontal bars with values. One count per station; bars compare magnitudes and the long names fit on the y axis.
- Source: data_overview/part1_combined.csv
- Needs the DWR records: No to draw (saved summary); yes to recompute

## Figure 3.2: fig_3_2_front_extents
- Question: Q1 context: how far the salt fronts travel each year
- Message: The 0.5 psu front reaches 258 to 275 km inland every year, and its seaward end is censored in three of four years.
- Chart: Range plot with end values. Each year has a minimum and a maximum position; a range bar shows both, and an arrow shows a censored end honestly.
- Source: report_front_extents.csv
- Needs the DWR records: No to draw; yes to recompute

## Figure 3.3: fig_3_3_discharge_trailing_means
- Question: Features: why trailing discharge means are used
- Message: Longer windows smooth the flood peak and carry the memory of past flow into the dry season.
- Chart: Time series lines (log y), values at the last day. Discharge spans two orders of magnitude over time; a log scale keeps low flow readable.
- Source: driver_table_daily.csv
- Needs the DWR records: No
- Labels: 3.3: no value labels; each line is named at its end.

## Figure 3.4: fig_3_4_rows_by_class
- Question: Data: what the models are asked to forecast
- Message: Most targets are below 0.5 psu, and brackish targets come mainly from Ballingho, Pakaliba and Kaur.
- Chart: Horizontal stacked bars with shares. Shows each station's total and its make up by salinity class at once; segments too narrow for their share have it beside the bar.
- Source: forecast_rows_dev.csv
- Needs the DWR records: No to draw; yes to recompute

## Figure 3.5: fig_3_5_walk_forward_folds
- Question: Method: how training, validation and test periods are separated
- Message: Each validation or test period starts 30 days after the last training origin, so no training target overlaps it.
- Chart: Timeline (Gantt style). Periods are intervals in time; a timeline shows their order, length and the purge gap.
- Source: baseline_predictions_val.csv, forecast_rows_dev.csv, forecast_rows_test1.csv, test2_field_salinity.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: A timeline, not a value chart: the bars carry their period names, not values.

## Figure 3.6: fig_3_6_reference_forecasts
- Question: Method: which reference forecast sets the benchmark
- Message: Damped persistence has the lowest RMSE of the three references at every lead.
- Chart: Points joined by lines over ordered lead categories, with values. Lead is ordered but unevenly spaced; categories keep each lead readable.
- Source: baseline_scores.csv (pooled)
- Needs the DWR records: No to draw; yes to recompute
- Note: Scores as saved (negative forecasts set to zero). Values rounded to one decimal (psu).
- Labels: 3.6: values for damped persistence only; each line is named at its end.

## Figure 3.7: fig_3_7_threshold_shares
- Question: Data: how often the warning thresholds are crossed in each period
- Message: Test set 1 is saltier than validation: 57% of its target days are above 0.5 psu and 32% above 5 psu, against 45% and 20%.
- Chart: Grouped vertical bars, two panels. Two periods compared station by station for two thresholds; grouped bars keep each pair side by side.
- Source: dissertation_table_threshold_shares.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Test set 1 has no target days at Tendaba, Pakaliba and Bansang (marked 'no data').

## Figure 4.1: fig_4_1_seasonal_salinity
- Question: Q1: how salinity changes through the year at each station
- Message: Salinity peaks in June and July and is flushed out from August to October; the range narrows inland.
- Chart: Heatmap (station by month). Two categorical axes and one value per cell; colour on a log scale spans 0.02 to 23 psu.
- Source: station_day_target.csv (development period, floor and spike days left out)
- Needs the DWR records: No to draw; yes to recompute
- Note: Heatmap: no value labels added (cell values kept as before).

## Figure 4.2: fig_4_2_monthly_max_front
- Question: Q1: how far inland the fronts reach month by month
- Message: The 0.5 psu front reaches about 265 to 275 km in each dry season and retreats with every flood.
- Chart: Time series with markers and values, gaps kept. Monthly values over time; unjoined gaps show where too few days were bracketed.
- Source: front_0p5psu_dev_provisional.csv, front_5p0psu_dev_provisional.csv
- Needs the DWR records: No to draw; yes to recompute
- Labels: 4.2 (0.5 psu front, monthly maximum): the dry season peak of 2015, 2016 and 2017 labelled (3 of 3 placed).

## Figure 4.3: fig_4_3_dry_season_flow
- Question: Q5: has dry season river flow changed since 1981
- Message: Both indicators decline (Sen's slope -0.456 and -0.162 m³/s per year) with a change point after 2000/01.
- Chart: Points joined by lines, with trend line, change point and values. One value per year over time; the trend and the step are the message.
- Source: q5_low_flow_indicators.csv, q5_low_flow_trend_tests.csv
- Needs the DWR records: No
- Note: Discharge values rounded to whole m³/s. Sen's slope line uses the Sen intercept from the saved indicator values; the slope matches the saved test table. The Pettitt year is the last year of the first segment, so the line sits after 2000/01.
- Labels: 4.3: no point labels; Sen's slope printed in each panel and the change point labelled 2000/01.

## Figure 4.4: fig_4_4_skill_by_lead
- Question: Q2, Q3: does any model beat damped persistence, and at which lead
- Message: No model beats damped persistence significantly at any lead; XGBoost gains at long leads, and loses significantly at lead 1.
- Chart: Points joined by lines with values, 2 by 2 panels (validation and test set 1; linear and tree models, networks). Skill against a baseline at four ordered leads; the zero line is the baseline, the same y range in all panels allows comparison, and a star marks significance.
- Source: dissertation_table_4_2_skill_validation.csv, dissertation_table_4_2_skill_test1.csv (values and stars as in Tables 4.1 and 4.2), diebold_mariano_validation.csv, test1_diebold_mariano.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Networks at lambda 0. Skill in RMSE form (1 - RMSE / RMSE of damped persistence), as in Tables 4.1 and 4.2.
- Labels: 4.4 (Validation folds: linear and tree models): lines named at their end; 3 of 4 values labelled (the three named values and every starred value).
- Labels: 4.4 (Test set 1: linear and tree models): lines named at their end; 3 of 3 values labelled (the three named values and every starred value).
- Labels: 4.4 (Validation folds: networks): no value labels; 1 significant point(s) marked with a star.
- Labels: 4.4 (Test set 1: networks): no value labels; 0 significant point(s) marked with a star.

## Figure 4.5: fig_4_5_kaur_test1
- Question: Q2: what the forecasts look like against the record
- Message: XGBoost roughly halves the error at lead 30; both fall short of the 2019 peak.
- Chart: Time series, two panels, yearly peaks marked with values. Forecast and observation over the same dates show timing errors that a score hides.
- Source: model_predictions_test1.csv.gz, baseline_predictions_test1.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Observations solid black (thicker); damped persistence thin, black and dashed. Message confirmed with test1_scores_by_station (Kaur, common rows): lead 30 RMSE 1.757 (XGBoost) against 3.453 (damped persistence).
- Labels: 4.5 (Lead 30): the RMSE at Kaur as a note and the observed 2019 peak labelled.

## Figure 4.6: fig_4_6_test2_by_lead
- Question: Q2: how the models do on the field visits without recent salinity
- Message: XGBoost without salinity inputs has the lowest RMSE at every lead, all four forecasts are almost unbiased, and neither sensitivity changes the order.
- Chart: Points joined by lines with values, two panels (RMSE and bias), hollow sensitivity markers. Accuracy and systematic error at four ordered leads; hollow markers show both sensitivities without a second chart.
- Source: test2_scores.csv, test2_sensitivity_found_after_test.csv, test2_sensitivity_tds050.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Values on the main lines only (one decimal, psu).
- Labels: 4.6 (RMSE): lines named at their end; lowest and highest point of XGBoost, Climatology, GRU labelled (two decimals, psu).
- Labels: 4.6 (bias): lines named at their end; lowest and highest point of XGBoost, Climatology labelled (two decimals, psu).

## Figure 4.7: fig_4_7_warning_f1
- Question: Q2: how well the forecasts warn of the 0.5 and 5 psu thresholds
- Message: At lead 1 every model reaches an F1 of 0.94 or more; at lead 30 XGBoost warns best for 5 psu on test set 1 (0.97 against 0.84 for damped persistence), but at 0.5 psu it falls below damped persistence.
- Chart: Points joined by lines with values, 2 by 2 panels (threshold by period). One score per model at four ordered leads for each threshold and period; the same y range in every panel, and the base rate printed in each.
- Source: dissertation_table_warnings_f1_validation.csv, dissertation_table_warnings_f1_test1.csv (Tables 4.4 and 4.5)
- Needs the DWR records: No to draw; yes to recompute
- Note: The base rate is the share of target days above the threshold (from the same tables); it is printed rather than drawn, as it is not on the F1 scale.
- Labels: 4.7 (Validation, 0.5 psu): coloured lines named at their end; 2 of 2 values labelled.
- Labels: 4.7 (Test set 1, 0.5 psu): coloured lines named at their end; 2 of 2 values labelled.
- Labels: 4.7 (Validation, 5 psu): coloured lines named at their end; 0 of 0 values labelled.
- Labels: 4.7 (Test set 1, 5 psu): coloured lines named at their end; 2 of 2 values labelled.

## Figure 4.8: fig_4_8_cost_cpu_t4
- Question: Q3: what the networks cost on the hardware an agency could use
- Message: On the T4 GPU the GRU, LSTM and TCN fit 8 to 28 times faster than on the CPU and the transformer at least 23 times; XGBoost and DLinear gain little, and MLR and the random forest have no GPU version.
- Chart: Dumbbell (log x). Two times per model whose ratio is the message; a log scale spans 0.06 seconds to over 24 minutes.
- Source: timing_experiment/timing_common_hardware_section_4_3.csv (columns 'CPU forecasts, all leads (s)' and 'GPU forecasts, all leads (s)')
- Needs the DWR records: No
- Note: The timing experiment saved one time per model for all four leads together (fold 2, fit and forecast), so the four leads share one point; times per lead were not saved. Values: two significant figures below 10 s, whole seconds above.

## Figure 4.9: fig_4_9_skill_against_cost
- Question: Q3: does more tuning cost buy more skill
- Message: XGBoost is both the cheapest tuned model and the most skilful at lead 30; the networks cost far more for no gain.
- Chart: Scatter, log x. Two continuous measures per model; a log scale spans 0.14 to over 53 hours.
- Source: timing_experiment/timing_common_hardware_section_4_3.csv, dissertation_table_4_2_skill_validation.csv
- Needs the DWR records: No
- Note: A scatter, not a line or bar chart: points carry the model name.

## Figure 4.10: fig_4_10_training_validation
- Question: Q3: which models overfit
- Message: The random forest fits its training rows far more closely than validation; XGBoost has the smallest gap.
- Chart: Dumbbell with values. Two values per model whose distance is the message.
- Source: training_diagnostic_table.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Values rounded to one decimal (psu).

## Figure 4.11: fig_4_11_driver_shares_by_lead
- Question: Q4: which drivers XGBoost relies on, and how this changes with lead
- Message: Latest salinity dominates at lead 1; by lead 30 discharge and distance together outweigh it.
- Chart: 100% stacked vertical bars with every share. Shares of one whole at four ordered leads; stacking shows the shift in composition. Shares under 5% are printed beside the bar with a leader.
- Source: attribution_xgb_shap_by_lead.csv
- Needs the DWR records: No to draw; yes to recompute
- Labels: 4.11: shares labelled only for latest salinity, discharge and distance at leads 1 and 30 (shares under 5% beside the bar).

## Figure 4.12: fig_4_12_driver_shares_by_station
- Question: Q4: does the driver mix differ along the river
- Message: At lead 1 latest salinity holds 92 to 95% everywhere; at lead 30 distance gains most at the upstream stations.
- Chart: Two heatmaps (station by driver group). Two categorical axes with a share in each cell; printed values keep exact numbers.
- Source: attribution_xgb_shap_by_station.csv
- Needs the DWR records: No to draw; yes to recompute
- Note: Heatmap: no value labels added (cell values kept as before).

## Figure 4.13: fig_4_13_shap_beeswarm
- Question: Q4: how each input moves the XGBoost forecast, row by row
- Message: At lead 30 high discharge lowers the forecast and low discharge raises it, the response estuarine theory predicts; at lead 1 the latest salinity dominates.
- Chart: SHAP beeswarm, two panels. Shows the direction and size of each feature's effect for every row, not only its average importance.
- Source: dissertation_figures/xgb_shap_rows_validation.csv.gz (refit of the frozen XGBoost, checked against its frozen forecasts)
- Needs the DWR records: No to draw (saved SHAP rows); yes to recompute (forecast rows come from the DWR records)
- Note: No value labels (beeswarm). Five seed average of exact TreeSHAP values (XGBoost pred_contribs) on the raw model output, before negatives are set to zero. All validation rows of both folds (Tables 4.8 and 4.9 use the common rows only, so their means differ slightly). Day of year sine and cosine are left out of the top 10.

## Figure 4.14: fig_4_14_shap_dependence_q_mean30
- Question: Q4: how the 30 day mean discharge acts on the lead 30 forecast
- Message: The 30 day mean discharge acts mainly in the driest conditions, raising the lead 30 forecast by up to 0.35 psu below about 15 m³/s; above that its effect is small and mostly negative.
- Chart: SHAP dependence scatter (log x). One continuous input against its effect; colour shows how the effect differs along the river.
- Source: dissertation_figures/xgb_shap_rows_validation.csv.gz
- Needs the DWR records: No to draw (saved SHAP rows); yes to recompute
- Note: No value labels (dependence plot).

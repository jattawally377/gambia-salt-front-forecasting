import sys, json
sys.path.insert(0, sys.argv[1])
from pdfkit import *
R = json.load(open(sys.argv[2], encoding="utf8"))
s = []
s += [P("Record of adjustments to the analysis plan", "title"),
      P("River Gambia salinity forecasting dissertation. Prepared for Wally S Jatta from the Colab notebook Gambia_Salinity_Dissertation.ipynb, 5 to 13 November 2026.", "sub")]
s += [P("Purpose and summary", "h1"),
      P("This report records everything in Phases 1 to 9 that differed from the proposal or from the working brief, every choice made where the proposal was silent, and each small change along the way. "
        "It covers the analysis up to and including the linear and tree based models. Neither test set was opened or scored."),
      bullets(R["summary_bullets"])]

s += [P("1. Decisions made by the owner during the work", "h1"),
      table(["Topic", "Decision", "Phase"], [
          ["EC and TDS values", "Kept unchanged on 5 November. On 11 November rows where EC equals TDS were corrected to EC / 0.64 and flagged \"corrected\" (part A).", "2"],
          ["Pakaliba water level", "Keep readings as they are. Fact 11 applied as written. Flat days flagged and kept, with a sensitivity check (part A).", "2"],
          ["Mismatch with DWR salinity", "Accepted. The fact 9 formula stays.", "2"],
          ["Banjul March and April 2016", "Kept in and flagged on 5 November. On 11 November Banjul Harbour from 1 February to 30 April 2016 was excluded as a sensor drift episode, replacing the February rule (part A).", "2"],
          ["Tied high water readings", "Earliest tied reading used until 11 November, then the middle reading of the tied run (part A).", "2"],
          ["Driver choices of fact 21", "Approved as listed in Section 4.", "3"],
          ["Discharge and rainfall end date", "Extended to the end of August 2026. Two missing discharge days accepted.", "3"],
          ["Season definition", "High flow August to October, low flow November to July, replacing a June to October wet season.", "4"],
          ["Non monotonic days", "The front uses the most landward crossing.", "4"],
          ["Feature rules", "Origin is the end of day t. Evaporation and wind use 7 and 30 day means. Day of year taken at the origin. Air temperature not a model input.", "5"],
          ["Notebook layout", "From Phase 5, Markdown comes before code: feature text, code, target text, code and results.", "5"],
          ["Forecasts below zero", "Set to zero for all baselines and models.", "6"],
          ["Validation rows", "Chosen by target date.", "6"],
          ["DLinear inputs", "30 day sequences of past salinity and discharge.", "6"],
          ["Screening and tuning", "Top ten of twenty lag features kept. One Optuna study per model, one setting across leads. Natural salinity units.", "7"],
          ["Running to the end", "On 6 November the owner asked for the task to be completed overnight, so approval stops after Phase 8 were not taken.", "8"],
      ], [45, 113, 12])]


s += [P("1b. Adjustments of 11 November 2026 (part A)", "h1"),
      P("The owner set seven target and evaluation decisions on 11 November. Steps 5 and 6 and everything after them were rerun with the same settings and seeds. The tuned models were refitted, not retuned."),
      table(["Item", "Author's decision", "Effect"], [
          ["1. Flat water level days", "Pakaliba (725) and Basse (12) days stay in and keep their flag. Scores are reported with and without them.", "Without them XGBoost skill is 0.161, 0.251 and 0.207 at leads 7, 14 and 30, against 0.088, 0.150 and 0.101 with them. Recorded as a limitation and for future work."],
          ["2. Banjul drift episode", "Banjul Harbour from 1 February to 30 April 2016 excluded: DWR's salinity column stops in February and is empty in March and April, conductivity rises each month from 56.7 to 68.7 mS/cm, and the months either side match DWR closely. This replaced a first rule, set earlier the same day, that excluded values above 42.", "86 days excluded (29, 31 and 26). All 72 days above 42 fall in the window. Target days fall from 7,702 to 7,645."],
          ["3. Tied high water readings", "Middle reading of the tied run.", "Middle against earliest differs by more than 0.1 on 703 days, most at Pakaliba (309) and Ballingho (245)."],
          ["4. EC equal to TDS", "PSS-78 from EC / 0.64 compared with DWR above 2.", "Median difference 0.0642, against 0.0534 on other rows and 4.7991 as recorded. Rows corrected and flagged. \"Close to\" was read as at most twice the other rows' median."],
          ["5. Front brackets", "Only two adjacent reporting stations count. Others flagged and left out of annual summaries.", "0.5 psu: 1,068 bracketed days, 275 non adjacent. 5 psu: 674 and 163. The Pettitt change point is no longer significant."],
          ["6. Date check", "Closed. The reading at 01/04/2015 00:15 matched the raw DWR file for water level and conductivity.", "Removed from the open issues."],
          ["7. Skill formula", "Skill is 1 minus the ratio of RMSEs. MSE based skill reported alongside.", "XGBoost MSE based skill 0.168, 0.277 and 0.192 at leads 7, 14 and 30."],
          ["Rerun check", "Stop and ask if any RMSE changes by more than 5 percent.", "Against the scores before part A, MLR changed by -8.0, -14.8 and -9.5 percent at leads 7, 14 and 30, and DLinear by -15.0 percent at lead 1, all improvements. The owner chose not to retune. MLR has no tuned settings."],
      ], [34, 64, 72])]

s += [P("1c. Decisions of 12 November 2026", "h1"),
      P("After a break the work was restored from the Drive outputs without retuning. The owner then set four decisions. The main run is unchanged: it keeps the Banjul exclusion and every score in Section 1b."),
      table(["Item", "Author's decision", "Effect"], [
          ["1. Package versions", "gsw, optuna and pymannkendall are pinned in the setup and restore cells to 3.6.23, 5.0.0 and 1.4.3, the latest releases and the versions in requirements.txt.", "No effect on results. A runtime reset can no longer pull a different version."],
          ["2. Banjul drift sensitivity (Steps 23b and 24b)", "The Banjul test of Steps 23 and 24 is repurposed: the 86 drift days are put back, flagged, and every baseline and model is refitted with its tuned settings, not retuned.", "Baselines unchanged. 6 of 16 model changes exceed the seed range. XGBoost still beats damped persistence at leads 7, 14 and 30 (skill 0.075, 0.126 and 0.126, against 0.088, 0.150 and 0.101). Random forest no longer does at any lead (lead 30 skill 0.016, against 0.059). Banjul itself (39 to 68 rows) moves in both directions."],
          ["3. Year types", "Rule and thresholds unchanged. Each year shows its mean discharge and percentile in the 1981/82 to 2012/13 record. 2017/18 is described as at the dry edge of normal.", "2014/15 dry (59.1 m3/s, percentile 0.0), 2015/16 normal (185.2, 59.4), 2016/17 normal (186.9, 59.4), 2017/18 normal at the dry edge (140.9, 37.5), 2018/19 wet (296.1, 96.9), 2019/20 normal (197.1, 59.4). Test set 1 has no dry year."],
          ["4. Test set 1 reporting", "The split stays. When test set 1 is scored it is reported by year and by season as well as pooled.", "48 of 670 test set 1 days (7.2 percent, 130 of 1,816 station days) have discharge above the development maximum of 1,243.4 m3/s (1 September 2016), the first on 29 August 2018. Nothing was scored."],
      ], [34, 64, 72])]

s += [P("1d. Decision of 13 November 2026: temperature limit", "h1"),
      P("The main run is unchanged. The decision adds a flag only, and a sensitivity run measures what the flagged days do to the models."),
      table(["Item", "Author's decision", "Evidence or effect"], [
          ["1. Temperature limit", "35 °C stays the only temperature limit. No 32 °C plausibility limit is added.", "PSS-78 is defined for -2 to 35 °C. DWR's chief hydrologist attributes the extreme temperature values to sensor malfunction (personal communication). Step 6.10: 60 target days between 32 and 35 °C (0.78 percent; Pakaliba 42, Kuntaur 15, Kaur 2, Ballingho 1), all in the development period and none in test set 1. Recomputing their salinity at 32 °C changes it by at most 0.143 psu and moves no value across the 0.5, 2 or 5 psu thresholds."],
          ["2. Flag", "The 60 days are flagged in station_day_target.csv as flag_temp_32_35.", "No value changed (every other column identical). No feature or model reads the column: forecast rows, baseline and model files are byte identical to the part A reference."],
          ["3. Training sensitivity (Step 24c)", "Every baseline and model refitted without the 60 days as training targets, no retuning, both runs scored on the same 12,686 validation rows with the 60 days left out.", "2 of 16 pooled model changes exceed the seed range, both small (multiple linear regression at leads 14 and 30). XGBoost still beats damped persistence at leads 7, 14 and 30 and random forest at leads 14 and 30. The largest station change is random forest at Tendaba, lead 1 (27.37 percent of a very small RMSE)."],
          ["4. Labels and layout", "Decisions are labelled Author's decision. Step 30 renumbered Step 6.10, and the starter cell at the end of the notebook removed.", "Code and outputs unchanged by the relabel."],
      ], [34, 64, 72])]

s += [P("2. Differences from the proposal", "h1"),
      table(["Proposal says", "What was done", "Reason"], [
          ["Development period June 2014 to June 2019. First test set July 2019 to March 2020.", "Development period June 2014 to May 2018. Test set 1 June 2018 to March 2020 (1,031 station days after the part A tie rule, against 1,032 in fact 18).", "Set in the brief (facts 17 and 18): the proposal's test period held only 109 station days."],
          ["Station distance from snapping to the river centreline, checked against tidal phase.", "Fixed distances from fact 5 used.", "Already verified. The brief says not to derive them again."],
          ["Salinity below 2 is missing from the DWR column.", "True at most stations, but DWR's column reaches 0.08 at Ballingho in 2018 (3,443 rows at or below 2).", "A data finding. DWR's column is not the target."],
          ["Persistence expected strongest at short leads and climatology at long leads.", "Damped persistence is strongest pooled at every lead.", "A result, not a change. Fold 1 still favours persistence at leads 1, 7 and 14."],
          ["Equal budget of 100 Optuna trials for every model.", "100 trials for DLinear, random forest and XGBoost. Multiple linear regression has nothing to tune.", "Fact 25 lists the tunable models."],
          ["Second input setting without past salinity for the two strongest models.", "Not run.", "Fact 22 limits this task to the main setting."],
          ["SHAP, permutation importance, front position scoring and warning scores.", "Not run.", "Outside this task, which ends at Section 3.5.3 and the validation folds."],
          ["Accuracy assessed on both test sets.", "Not done. Test rows were not even built.", "Facts 18 and the verification rules."],
          ["Trends on the full record.", "Development period only, marked provisional.", "Fact 27. To be rerun after the test sets are scored."],
      ], [58, 62, 50])]

s += [P("3. Where the data did not match the brief", "h1"),
      table(["Fact", "Finding", "Outcome"], [
          ["Fact 7: TDS is 0.64 x EC", "Fails at Ballingho, Kaur and Kuntaur on rows where EC equals TDS (24,469 rows). Holds on all other rows, maximum difference 0.008.", "Corrected to EC / 0.64 and flagged (owner, 11 November)."],
          ["Fact 8: match to DWR within 0.01", "Median difference 0.0534, only 0.45% of rows within 0.01. The gap is systematic and shrinks if temperature is shifted by about -0.2.", "Accepted by owner. Cause unknown."],
          ["Fact 8: DWR stops at 2.00", "Minimum is 0.08. 157 rows equal exactly 2.00.", "Target not affected."],
          ["Fact 12: Banjul ceiling", "742 records above 39 confirmed, but only 3 rows at 42.00. March and April medians are about 45, not 40. No May rows. 6,482 rows above 42.", "From 11 November February to April 2016 excluded as sensor drift (owner)."],
          ["Fact 15: counts", "7,702 station days against 7,735 (-0.43%). 33 Tendaba days in May and June 2016 have TDS of zero. Counts 787 and 43 match exactly.", "Explained. Days left empty. 7,645 days after the part A exclusion."],
          ["Proposal Table 1", "Bansang and Basse rows run to 2019, but usable salinity ends in 2017 and 2016. Table 1 is right for usable data.", "None needed."],
      ], [42, 88, 40])]

s += [P("4. Choices made where the proposal was silent", "h1"),
      table(["Item", "Choice"], [
          ["GloFAS cell", "13.475, -13.725 at Gouloumbou, upstream of Basse. Dates moved back one day because each stamp marks the end of a 24 hour average."],
          ["Rainfall area", "Catchment above Gouloumbou: 314 HydroBASINS level 12 sub basins, 42,209 km2, 1,400 CHIRPS cells, cosine latitude weights."],
          ["ERA5-Land area", "Lower estuary box -16.75, 13.15, -14.20, 13.85 for evaporation, temperature and wind."],
          ["Tide location", "13.45, -16.58, EOT20 extrapolated from ocean cells within 50 km."],
          ["Discharge windows", "Lags 1, 7, 14, 30 days. Trailing means 7, 14, 30, 60, 90, 120, 180 days."],
          ["Rainfall windows", "Lags 7, 14, 21, 30, 45, 60 days. Trailing totals 90, 120, 165 days."],
          ["Recession rate", "(ln Q(t) - ln Q(t-7)) / 7 per day. Floor of 1 m3/s before the power of minus one third."],
          ["Wind speed", "From daily mean u and v, which slightly understates true speed."],
          ["Spring to neap position", "Mean lunar cycle of 14.77 days, as a sine and cosine, on the target date."],
          ["Spike rule window", "Three days either side plus the day itself, with at least three values. Ratio above 10 or below 0.1."],
          ["Front interpolation", "Linear in salinity between the most landward station at or above the threshold and the next reporting station. From 11 November only brackets of two adjacent reporting stations count (owner, part A)."],
          ["Climatology and rho", "Mean over 15 days either side. Rho needs at least 30 training pairs, otherwise no forecast is made. Negative rho is used as estimated."],
          ["Scoring rows", "Rows where all three baselines exist. Banjul drops out because it has no August to October training data, and is reported separately."],
          ["Real difference test", "A difference counts as real if it exceeds the range across the five seeds."],
          ["Year type", R["year_type"]],
          ["Tree settings", R["tree_settings"]],
      ], [42, 128])]

s += [P("5. Changes to data sources and methods along the way", "h1"),
      bullets([
          "The earlier file gambia_daily_model_matrix.csv was not reused. Its discharge was one day out and its basin rainfall was really a whole box mean.",
          "Discharge from 1 July 2026 uses the GloFAS intermediate product, because the consolidated product ends on 30 June 2026. These 62 days are flagged.",
          "August 2026 rainfall came from CHIRPS in Earth Engine, because the original server could not be reached. For July 2026 the two match with r 1.0. These 31 days are flagged.",
          "None of the driver updates affect the development period or test set 1.",
          "Only the 15 minute sensor rows were uploaded to Colab, so test set 2 never reached the runtime.",
          "From Phase 5 test set rows were not built, which is stricter than the brief required.",
      ])]

s += [P("6. Technical events", "h1"),
      bullets(R["events"])]

s += [P("7. Open issues", "h1"),
      bullets(R["open_issues"])]

s += [P("8. Verification", "h1"),
      table(["Check", "Result"], R["verification"], [100, 70])]
build(sys.argv[3], s, "Record of adjustments, River Gambia salinity forecasting", "Wally S Jatta")

# Forecasting salinity intrusion in the River Gambia: analysis artefact

MSc dissertation artefact: a comparative machine learning study of baseline and complex models for forecasting daily
salinity at eight river stations of the Department of Water Resources (DWR), The Gambia, 1, 7, 14 and 30 days ahead.

## What the study and the notebook do

The study recalculates practical salinity (PSS-78) from the DWR 15 minute sensor records (June 2014 to March 2020), takes
one value per station per day at high water slack, and forecasts it from 35 features known at the forecast origin: past
salinity, GloFAS river discharge, CHIRPS basin rainfall, ERA5-Land evaporation, temperature and wind, EOT20 tide and the
season. Three baselines (persistence, climatology and damped persistence) are compared with multiple linear regression,
DLinear, random forest, XGBoost, GRU, LSTM, TCN and transformer models, the neural networks with and without a physics
penalty. Settings are tuned on two expanding walk forward validation folds and frozen; the two held out test sets (June
2018 to March 2020, and the 2023 to 2026 field visits) are each scored once, after the freeze.

The notebook `Gambia_Salinity_Dissertation.ipynb` holds the whole analysis in order: setup, data, target, drivers,
exploratory and trend analysis, feature engineering, baselines, linear models, tree models, evaluation and model
comparison (including the neural networks, the freeze and both test sets), and the reports and tables for the
dissertation. The Dissertation map at the top lists the section of every table and figure. The notebook is saved with
the outputs of the full run made with the DWR records.

## Folder layout

```
Gambia_Salinity_Artefact/
  README.md                           this file
  requirements.txt                    exact package versions
  MANIFEST.csv                        every file: path, size, SHA-256, purpose, source, DWR derivation
  Gambia_Salinity_Dissertation.ipynb  the notebook, with all outputs
  Gambia_Salinity_Outputs/            saved outputs read by the notebook (the folder OUT)
    dissertation_figures/             final figures (PNG, 300 dpi), figures_index.md, contact_sheet.png, spot checks
    timing_experiment/                timing on common hardware (CPU and T4 GPU)
    data_overview/                    station summary tables of the sensor records (counts and ranges only)
    freeze_manifest.csv, .sha256      the frozen settings and the SHA-256 of every frozen file
    *.db, best_*.json, phase_e_*.json Optuna studies, tuned settings and lambda sweeps
    *.csv                             result tables and scores (aggregates only)
  public_drivers/                     public driver data, extraction scripts, SOURCES.md (attribution and licences)
```

## How to run it in Colab

1. Unzip `Gambia_Salinity_Artefact.zip`.
2. Choose where the outputs folder goes, then set `OUT`, the first setting in the configuration cell:
   - Google Drive (outputs kept between sessions): upload the folder `Gambia_Salinity_Outputs` to the top level of
     MyDrive, so that its path in Colab is `/content/drive/MyDrive/Gambia_Salinity_Outputs`. This is the default value of
     `OUT`; the notebook asks for access to Google Drive.
   - The Colab runtime (no Drive): upload the zip to `/content` and unzip it there (`!unzip -q Gambia_Salinity_Artefact.zip`),
     then set `OUT = "/content/Gambia_Salinity_Artefact/Gambia_Salinity_Outputs"`. Drive is then not mounted. Files in
     the runtime are deleted when the runtime ends.
3. Open `Gambia_Salinity_Dissertation.ipynb` in Colab (File, Upload notebook) and run all cells (Runtime, Run all). In the
   default mode the run takes about one to two minutes on the standard CPU runtime and ends with no errors.
4. To rerun the driver table steps from the public data, upload the files in `public_drivers/` to `/content` before
   running. Without the DWR records the saved driver table is not overwritten, and two checks print one line and are
   skipped: GloFAS against the GRDC gauge (GRDC data removed, see below) and EOT20 against the measured Banjul range.

## How the notebook decides between loading saved results and recomputing

The decision is made by file existence; there is no `REFIT` setting.

- Refits: each step loads its saved forecasts, scores, costs and settings when all of its files exist in `OUT`, and fits
  only when one is missing. To refit a step, delete its saved files (this needs the DWR records). Each Optuna study is an
  SQLite file in `OUT` and resumes, running only missing trials, so a complete study runs none. An existing
  `freeze_manifest.csv` is never rewritten.
- `RETUNE_DLINEAR = False` (DLinear tuning cell, section 8): `True` reruns the 100 trial DLinear study (needs the DWR
  records).
- `RUN_TIMING = False` (timing cell, section 10): `False` loads the saved timing tables and draws them; `True` reruns the
  timing experiment on common hardware (needs the DWR records and the models of the earlier sections; about 4 hours on a
  CPU runtime, plus a T4 GPU runtime for the GPU part).
- Without the DWR records the notebook never overwrites a saved result in `OUT`, and saved gzip files are never rewritten
  with identical content, so the frozen files keep their SHA-256. New files are still written: a default run adds SVG
  copies of the figures, a size reference folder under `dissertation_figures/` and seven exploratory graphs in `figures/`.

## What runs without the DWR records, and what needs them

The DWR sensor and field records, and every table built from them row by row, are not included: `station_day_target.csv`
(the daily target), the forecast rows, every saved forecast file (each carries the observed salinity beside the forecast),
the per row SHAP values, the field visit salinity and the daily salt front positions. Cells that need them carry the line
`%%needs_dwr_records`; without the records such a cell prints one line, "Skipped: ... needs the DWR records, which are not
in this runtime.", and the run continues. With the records in `/content` (and the derived tables in `OUT`), the same cells
run in full. The lists below are the result of the default run of this artefact (181 code cells).

### Cells that run without the DWR records (33 cells)

These cells use only the saved result tables, scores, settings, timing files and public data in this artefact.

**Dissertation map** (1)

- Libraries used throughout the notebook. Packages that Colab does not preinstall are installed first, with ...

**1. Setup** (4)

- Configuration: stations and distances, thresholds, dates, seeds and file paths used throughout the notebook
- Style of the dissertation figures: Paul Tol muted palette, fonts, and the colour, line
- Results graphs: every results table printed by this notebook is shown as a graph chosen
- Connect Google Drive for persistent outputs

**2. Data** (1)

- Dissertation Figure 3.1: Readings by station. Drawn from saved files in the outputs folder only (no model ...

**4. Drivers** (3)

- Driver table (fact 21). The laptop extraction is checked here, then units are converted. No values are filled (loads the saved driver table; the public files in `public_drivers/` rebuild it)
- Graph for The daily drivers over the sensor period (June 2014 to March 2020)
- Graph for Discharge with the trailing mean windows chosen in driver choices (example years)

**5. Exploratory and trend analysis** (7)

- Dissertation Figure 3.2: Front extents by hydrological year. Drawn from saved files in the outputs folder ...
- Trend and change point tests: functions (Pettitt test, monthly maxima, one row of test results)
- Discharge and rainfall to the end of August 2026 (loads the saved driver table; the public files in `public_drivers/` rebuild it)
- Graph for Discharge and rainfall in 2026, with the extended days marked
- Long term low flow indicators for Q5. GloFAS discharge, complete hydrological years (August to July)
- Figures from the exploratory analysis (provisional)
- Dissertation Figure 4.3: Dry season flow. Drawn from saved files in the outputs folder only (no model is ...

**7. Baseline models** (1)

- Dissertation Figure 3.6: Reference forecasts by lead. Drawn from saved files in the outputs folder only ...

**10. Evaluation and model comparison** (16)

- Dissertation Figure 4.11: Driver shares by lead. Drawn from saved files in the outputs folder only (no ...
- Dissertation Figure 4.12: Driver shares by station. Drawn from saved files in the outputs folder only (no ...
- Freeze check. Every final model with its setting, its version (with or
- Dissertation Figure 4.4: Skill by lead (2 by 2). Drawn from saved files in the outputs folder only (no ...
- Dissertation Figure 4.6: Test set 2 by lead: RMSE and bias. Drawn from saved files in the outputs folder ...
- Dissertation Figure 4.10: Training against validation RMSE. Drawn from saved files in the outputs folder ...
- Graphs for the final validation comparison to test set 2 sensitivity with TDS / 0.50 sections. Saved ...
- Skill tables for dissertation Section 4.2 and Appendix A (report only)
- Warning scores pooled over stations and results by flow season, for dissertation Sections 4.2 and 4.4 ...
- Dissertation Figure 3.7: Share of target days above 0.5 and 5 psu. Drawn from saved files in the outputs ...
- Dissertation Figure 4.7: Warning F1 against lead. Drawn from saved files in the outputs folder only (no ...
- Complexity ladder, driver shares by station and appendix tables A.7 to A.10, for dissertation Sections 4.3 ...
- Timing on common hardware. Every frozen
- Tuning cost on the CPU. Five completed trial settings are sampled (seed 42)
- Dissertation Figure 4.8: Computational cost: CPU against T4. Drawn from saved files in the outputs folder ...
- Dissertation Figure 4.9: Skill against cost. Drawn from saved files in the outputs folder only (no model ...

### Dissertation figure cells that skip (8 cells)

These figures are drawn from row-level files. Their cells print one line and skip; the final PNG of each is included in
`dissertation_figures/`.

**5. Exploratory and trend analysis** (2)

- Dissertation Figure 4.1: Seasonal salinity by station. Drawn from saved files in the outputs folder only ...
- Dissertation Figure 4.2: Monthly maximum front position. Drawn from saved files in the outputs folder only ...

**6. Feature engineering** (2)

- Dissertation Figure 3.3: Discharge and trailing means. Drawn from saved files in the outputs folder only ...
- Dissertation Figure 3.4: Forecast rows by station and class. Drawn from saved files in the outputs folder ...

**7. Baseline models** (1)

- Dissertation Figure 3.5: Walk forward folds. Drawn from saved files in the outputs folder only (no model ...

**10. Evaluation and model comparison** (3)

- Dissertation Figure 4.13: SHAP beeswarm of the frozen XGBoost, leads 1 and 30. Drawn from saved files in ...
- Dissertation Figure 4.14: SHAP dependence of the 30 day mean discharge at lead 30. Drawn from saved files ...
- Dissertation Figure 4.5: Forecast against observed at Kaur. Drawn from saved files in the outputs folder ...

### Cells that need the DWR records (138 cells)

**1. Setup** (2)

- Inputs, environment and random seeds
- Graph for Number of 15 minute readings at each station, ordered by distance from Banjul

**2. Data** (21)

- Parse, structure checks, and verification of facts 4, 5, 7 and 14
- Graph for TDS to conductivity ratio and daily water level range, monthly medians by station
- Readings overview: setup. The sensor table is only read. Output goes to the data_overview folder only
- Readings overview: functions for the station tables and figures
- Readings overview table: Banjul Harbour
- Readings overview figure: Banjul Harbour
- Readings overview table: Tendaba
- Readings overview figure: Tendaba
- Readings overview table: Ballingho
- Readings overview figure: Ballingho
- Readings overview table: Pakaliba
- Readings overview figure: Pakaliba
- Readings overview table: Kaur
- Readings overview figure: Kaur
- Readings overview table: Kuntaur
- Readings overview figure: Kuntaur
- Readings overview table: Bansang
- Readings overview figure: Bansang
- Readings overview table: Basse
- Readings overview figure: Basse
- Readings overview: combined table (one row per station) and the present plus missing check

**3. Target** (29)

- Conductivity, PSS-78 salinity, and checks against DWR
- conductivity, salinity and checks against DWR diagnostics (read only): why calculated salinity differs ...
- Graph for Calculated PSS-78 salinity against DWR's salinity column (above 2), EC equal TDS rows shown apart
- One value per station per day (fact 11) and reconciliation with fact 15
- Tie break test. Among readings tied at the day's highest level, the earliest with valid salinity is used
- Where the extra Tendaba empty days come from
- Graph for Time of day of the high water slack reading, by station
- Exclusions, flags, Banjul assessment, and station_day_target.csv
- Graph for How every station day ends up in station_day_target.csv
- Target overview: setup and functions. station_day_target.csv is only read
- Target overview table: Banjul Harbour
- Target overview figure: Banjul Harbour
- Target overview table: Tendaba
- Target overview figure: Tendaba
- Target overview table: Ballingho
- Target overview figure: Ballingho
- Target overview table: Pakaliba
- Target overview figure: Pakaliba
- Target overview table: Kaur
- Target overview figure: Kaur
- Target overview table: Kuntaur
- Target overview figure: Kuntaur
- Target overview table: Bansang
- Target overview figure: Bansang
- Target overview table: Basse
- Target overview figure: Basse
- Target overview: combined table (one row per station), with the total and the previous 7,702 days
- High water slack readings above 32 °C and at most 35 °C (diagnostic only: the target file is read, never ...
- Graph for Each hot reading against the warmest neighbouring station on the same date

**4. Drivers** (1)

- Missing discharge days and the record of every choice for fact 21

**5. Exploratory and trend analysis** (7)

- Seasonal behaviour by station. PROVISIONAL: development period only (fact 27)
- Graph for Monthly median target salinity by station, development period (floor and spike days left out)
- 0.5 and 5 psu front positions. PROVISIONAL
- Graph for Yearly minimum and maximum front position (seasonal travel), 0.5 and 5 psu
- Test set 1 bracketing counts. test set 1 salinity is read only to count
- Trend and change point tests. PROVISIONAL, 48 months only. The front record is described
- Graph for Monthly maximum front position, described only

**6. Feature engineering** (6)

- Feature engineering functions
- Graph for How strongly the 35 features move together (Spearman correlation, lead 1 rows)
- Forecast rows for each lead (development period only)
- Graph for Forecast rows by station at lead 1, split by target salinity class
- Timestamp audit by perturbation
- Graph for The gap from origin to target date, and the age of past salinity, for every row

**7. Baseline models** (6)

- Walk forward split with assertions (facts 16, 17, 18)
- Graph for The two walk forward folds on the time axis
- Baselines inside each fold (facts 19, 23)
- Graph for Baseline RMSE at each lead on the common rows
- Baseline breakdown and sensitivity tests
- Graph for Damped persistence RMSE by station and lead (common rows)

**8. Linear models** (9)

- Shared setup for all models and the updated baselines
- Graph for The benchmark after setting negative damped persistence forecasts to zero
- Multiple linear regression
- Graph for Multiple linear regression, predicted against observed (seed 42)
- DLinear inputs, sequence audit and Optuna tuning
- Graph for DLinear Optuna trials, objective and best so far
- DLinear final runs with five seeds
- Graph for RMSE by lead for MLR, DLinear and the benchmark, with the range over five seeds
- Runtime restore: rebuilds the model state from the Drive outputs, so the tree models can run after a ...

**9. Tree models** (11)

- Random forest, tuning then final runs. Trials are saved to Drive so a disconnect cannot lose them
- Graph for Random forest tuning trials (left) and RMSE by lead against the benchmark (right)
- Effect of the Banjul drift exclusion, part 1. The drift days are put back, flagged, and the baselines,
- Random forest with 400 trees (check only). the tree range of 100 to 200 is
- XGBoost, tuning then final runs
- XGBoost study summary, printed as plain text
- Graph for XGBoost tuning trials (left) and RMSE by lead against the benchmark (right)
- Effect of the Banjul drift exclusion, part 2. XGBoost is refitted with its tuned setting, then every
- Graph for Change in validation RMSE when the Banjul drift days are put back, pooled (left) and Banjul ...
- Effect of the 60 days between 32 and 35 °C on training. Every baseline and model is refitted with its tuned
- Graph for Change in validation RMSE when the 60 days between 32 and 35 °C leave training, pooled (left) ...

**10. Evaluation and model comparison** (41)

- Comparison of all models
- Graph for Skill decay over lead time for all four models (left) and RMSE by flow season at lead 14 (right)
- Skill formulas and flat water level day sensitivity (part A, items 1 and 7)
- Rule for real differences. A difference between two models counts as real
- Station, year type, Banjul and cost
- Graph for Skill against the best baseline for each station
- Skill against parameter count
- Verification checks
- Graph for Latest target date in every table that feeds or scores a model, against the end of development
- Deep pipeline. Inputs, four lead outputs, wetter copy, physics penalty, early stopping split and the
- Smoke test. GRU, 5 Optuna trials, fold 1 only, lambda 0, then one timed epoch of each network for the
- DLinear in the deep pipeline, no physics penalty. a new 100 trial
- GRU in the deep pipeline. 96 trials at lambda 0, then lambda 0.01,
- Training setting for every neural model. Each lead's MSE is
- DLinear rerun under the common training setting for the neural models training setting. 100 trials, no physics
- GRU rerun under the common training setting for the neural models training setting, and the routine
- LSTM in the deep pipeline under the common training setting for the neural models setting (lead weighted ...
- Common inputs for every model and the MLR refit
- Random forest on the common inputs
- XGBoost on the common inputs with damped persistence as base margin
- Stop rule check for XGBoost on the common inputs (report only, stop rule). The XGBoost XGBoost setting is ...
- Window check. The main configurations of the GRU
- Test set 2 report, metadata only. the field visit records are
- MLR, random forest and XGBoost without the damped persistence start
- Physics penalty weighted by the lead weights for the
- Five seeds of the physics variant (option A penalty, lambda from lead weighted penalty sweep) for the GRU ...
- TCN and transformer under the same rules as the GRU and the LSTM, on GPU
- DLinear main configuration (best of the first study, dlinear_e2) with the option A lambda
- Final validation comparison. Validation rows only; no test set row is read
- Drivers and warnings on the final models and the validation rows
- Per row SHAP values for the frozen XGBoost (kept version: without the damped persistence start), ...
- Test set inputs
- Test set 1 forecasts. Every frozen model (freeze check settings, read from freeze_manifest.csv) is refitted
- Test set 1 scores. Scored once. Five seed average forecasts on the common rows (all three baselines
- Test set 2, field visits. The final XGBoost and the best network (drivers, warnings and fronts rule:
- Supplementary checks. Saved files only are read; no model is
- Test set 2 sensitivity with TDS / 0.50 for the one reading converted from TDS (found after
- Training diagnostic. For every final model (freeze check) and the
- Tables for the dissertation. Saved files, saved studies and the
- Report tables. Saved forecasts and saved result files only; no
- Timing table for dissertation Section 4.3 (report only): one row per model from the saved timing files of ...

**11. Reports and tables for the dissertation** (4)

- Final summary.md
- Build the two PDF reports from saved outputs
- Page check for the reports
- Final DWR report: draft label removed, content otherwise unchanged

**Dissertation figures** (1)

- Writes every dissertation figure file again (PNG at 300 dpi and SVG), with figures_index.md, ...

### Cells that never run in this version (2 cells)

Superseded runs kept for the record; each prints one line saying so.

**10. Evaluation and model comparison** (2)

- TCN in the deep pipeline under the common training setting for the neural models setting (lead weighted ...
- Transformer in the deep pipeline under the common training setting for the neural models setting (lead ...

### Frozen files a marker can verify

`freeze_manifest.csv` lists, for each of the 13 frozen models, the SHA-256 of its prediction file and of its defining
files. The defining files are included and can be re-hashed: `freeze_manifest.csv`, `best_dlinear_e2_option_a.json`, `best_gru_e2_option_a.json`, `best_lstm_e2_option_a.json`, `best_tcn_e2_option_a.json`, `best_transformer_e2_option_a.json`, `dlinear_e2.db`, `gru_e2_l0.db`, `lstm_e2_l0.db`, `phase_e_dlinear_e2_option_a_sweep.json`, `phase_e_gru_e2_option_a_sweep.json`, `phase_e_lstm_e2_option_a_sweep.json`, `phase_e_tcn_e2_option_a_sweep.json`, `phase_e_transformer_e2_option_a_sweep.json`, `rf_common_nostart.db`, `tcn_e2_l0.db`, `transformer_e2_l0.db`, `xgb_common_nostart.db`. The prediction files are not included,
because each holds the observed salinity row by row: `model_predictions_dlinear_e2_option_a.csv.gz`, `model_predictions_mlr_common.csv.gz`, `model_predictions_physics_option_a.csv.gz`, `model_predictions_rf_common_nostart.csv.gz`, `model_predictions_tcn_e2_option_a.csv.gz`, `model_predictions_transformer_e2_option_a.csv.gz`, `model_predictions_xgb_common_nostart.csv.gz`.

## Hardware and reproducibility

- The saved results reproduce exactly on the hardware they were frozen on. The neural networks (DLinear, GRU, LSTM, TCN
  and transformer, each with and without the physics penalty) were frozen on a Colab Tesla T4 GPU: refitted on a T4, every
  network matches its frozen forecasts within 0.0005 psu (the rounding of the saved files). Refits on a CPU differ by up to
  3.8 psu (GRU 2.83, LSTM 3.76 and TCN 1.69 psu; fold 2, seed 42); DLinear also reproduces on the CPU.
- MLR, the random forest and XGBoost were frozen on the Colab CPU runtime (Intel Xeon CPU @ 2.20 GHz, 2 logical CPUs,
  12.7 GB RAM) and reproduce there within 0.0005 psu. XGBoost refitted on the T4 GPU (device "cuda") differs from its
  frozen forecasts by up to 2.07 psu.
- To reproduce the reported results with the DWR records, run the networks on a T4 GPU runtime and MLR, the random forest
  and XGBoost on a CPU runtime. Seeds: 42, 123, 2024, 7 and 31415. The default mode needs no GPU.
- Package versions are in `requirements.txt`. Colab provides most of them; the first code cell installs `gsw`, `optuna`,
  `pymannkendall`, `pyTMD`, `shap`, `reportlab` and `pymupdf`.

## How to request the DWR data

The 15 minute sensor records and the field visit workbook belong to the Department of Water Resources (DWR), The
Gambia. They are not included in this artefact. Access has to be requested from the
Department, and the data may only be used under its data sharing conditions. With the records, place
`sensor_15min_only.csv.gz` and `Surface_Water_MASTER.xlsx` in `/content`; the notebook then rebuilds the target and every
table from them.

## Public data

The driver data are public. Sources, attribution and licences (GloFAS-ERA5, CHIRPS, ERA5-Land and EOT20) are given in
`public_drivers/SOURCES.md`. The column `old_matrix_discharge_grdc_obs_m3s` (GRDC observed discharge at Gouloumbou,
1981 to 1989) has been removed from both copies of `drivers_extracted.csv.gz`, because the GRDC data policy restricts
passing the data on. It was used only to check GloFAS discharge against the gauge, which the driver table step now
skips with one line when the column is absent; no model used it, and every other value in the file is unchanged.

## Authorship and use of AI

- The research design, the research questions, the data decisions and every approval were made by Wally S Jatta. Each
  choice is recorded in the notebook where it is applied, in the Markdown cell before the code.
- The code was written with AI assistance, following his written instructions section by section. He reviewed each
  section and approved or changed it before the next was written.
- The DWR data are used under the Department of Water Resources' data sharing conditions and are not included in this
  artefact.

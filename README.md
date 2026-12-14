# Forecasting the River Gambia's salt front 1 to 30 days ahead

MSc dissertation, Artificial Intelligence and Data Analytics, Northeastern University London, December 2026. Author: Wally S. Jatta. Supervisor: Dr Dimitrios Lekkas.

The full dissertation is in `docs/Dissertation_Wally_S_Jatta_Dec2026.pdf`.

## The question

Seawater moves up the River Gambia in the dry season and threatens rice irrigation and water supplies. The Department of Water Resources (DWR) of The Gambia has no forecasting model. This project asks how well models, from simple persistence to transformers, can forecast salinity at eight DWR stations and locate the salt front 1, 7, 14 and 30 days ahead, and what each model costs to run.

## Data

- **DWR records (not included).** 15 minute sensor records of conductivity, total dissolved solids, temperature and water level from eight stations, 2014 to 2020, plus field visits from 2023 to 2026. The records belong to DWR and were shared for research. They are not in this repository; `docs/ARTEFACT_README.md` explains how to request them.
- **Public drivers.** River discharge (GloFAS ERA5), rainfall (Climate Hazards Group InfraRed Precipitation with Station data, CHIRPS), evaporation and wind (ERA5 Land) and tides (EOT20). The extracted daily driver files are held back from this repository until their licences are confirmed [TO CONFIRM]; the extraction scripts `extract_drivers_local.py` and `extract_update.py` are included.

## Methods

1. Salinity recalculated from conductivity and temperature with the Practical Salinity Scale 1978 (PSS 78), with suspect readings flagged rather than deleted.
2. Eleven forecasts compared: persistence, damped persistence, climatology, multiple linear regression, random forest, extreme gradient boosting (XGBoost), DLinear, a gated recurrent unit (GRU) network, a long short term memory (LSTM) network, a temporal convolutional network (TCN) and a transformer.
3. Each tuned model searched in an Optuna study on two walk forward folds; settings and trials in `Gambia_Salinity_Outputs/dissertation_table_optuna_studies.csv`.
4. Every final model frozen with a file hash (`Gambia_Salinity_Outputs/freeze_manifest.csv`) before two independent test sets were scored once.
5. Differences tested with Diebold Mariano tests, Holm corrected (`Gambia_Salinity_Outputs/diebold_mariano_validation.csv`, `test1_diebold_mariano.csv`).
6. A physics informed penalty added to the networks; drivers explained with SHapley Additive exPlanations (SHAP) for XGBoost.

## Results

Skill is 1 minus the ratio of a model's root mean square error (RMSE) to the RMSE of damped persistence, so a positive value means the model beat damped persistence. An asterisk marks a difference that is statistically significant (worse).

Validation, from `Gambia_Salinity_Outputs/dissertation_table_4_2_skill_validation.csv`:

| | Lead 1 | Lead 7 | Lead 14 | Lead 30 |
|---|---|---|---|---|
| Damped persistence RMSE (practical salinity units, psu) | 0.368 | 1.304 | 1.872 | 2.558 |
| Random forest skill | -0.066* | 0.019 | 0.033 | 0.074 |
| XGBoost skill | -0.071* | 0.092 | 0.143 | 0.110 |

Test set 1, from `Gambia_Salinity_Outputs/dissertation_table_4_2_skill_test1.csv`:

| | Lead 1 | Lead 7 | Lead 14 | Lead 30 |
|---|---|---|---|---|
| Damped persistence RMSE (psu) | 0.392 | 1.221 | 2.009 | 2.882 |
| Random forest skill | -0.134 | 0.049 | 0.299 | 0.117 |
| XGBoost skill | -0.338* | -0.048 | 0.132 | 0.282 |

- No model beat damped persistence at lead 1. From lead 7 the tree models had the lowest error, but none of their gains was statistically significant.
- At lead 30 on test set 1 the effective number of independent days was between 15.4 and 28.3 across models, median 19.3 (`Gambia_Salinity_Outputs/dm_lags_and_effective_days.csv`).
- Cost per fit on the same 2 thread processor (`Gambia_Salinity_Outputs/dissertation_table_complexity_ladder.csv`): XGBoost 1.10 s, random forest 11.87 s. The networks were trained on a T4 graphics processing unit (GPU).
- All other tables and figures in the dissertation are written to `Gambia_Salinity_Outputs/` by the notebook.

Note: `Gambia_Salinity_Outputs/summary.md` is an interim summary from 12 November 2026, written before the test sets were scored. The dissertation PDF and the tables above are final.

## How to run

Open `Gambia_Salinity_Dissertation.ipynb` in Google Colab. The first cell installs and imports every library (versions in `requirements.txt`). By default the notebook loads the saved Optuna studies and frozen settings instead of retuning. Without the DWR records it can rebuild the tables and figures made from saved forecasts and scores, and check every frozen file against `freeze_manifest.csv`; anything built from the observed salinity needs the DWR records. Full instructions are in `docs/ARTEFACT_README.md`.

The notebook in this repository keeps its saved outputs, as submitted.

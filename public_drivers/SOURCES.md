# Public driver data: sources, attribution and licences

The files in this folder are the daily drivers that the notebook reads to build `driver_table_daily.csv`. Upload them to the
Colab runtime folder `/content` to rebuild that table; without them the notebook loads the saved table from the outputs folder.

| File | Content |
|---|---|
| `drivers_extracted.csv.gz` | Daily drivers 1981 to 2026 for the Gouloumbou basin and the estuary, extracted by `extract_drivers_local.py` |
| `drivers_update_2026.csv` | Discharge and rainfall extension to 31 August 2026, extracted by `extract_update.py` |
| `gouloumbou_basin.geojson` | Catchment above Gouloumbou, used for the basin rainfall mean |
| `extract_drivers_local.py`, `extract_update.py` | Scripts of the two extractions |

## Sources

**GloFAS-ERA5 river discharge reanalysis.** Copernicus Emergency Management Service (CEMS), Global Flood Awareness System,
dataset "River discharge and related historical data from the Global Flood Awareness System"
(https://ewds.climate.copernicus.eu/datasets/cems-glofas-historical). Used under the CEMS-FLOODS datasets licence, which
requires acknowledgement of the Copernicus Emergency Management Service. Reference: Harrigan, S. et al. (2020) GloFAS-ERA5
operational global river discharge reanalysis 1979-present. Earth System Science Data, 12, 2043-2060.

**CHIRPS daily rainfall.** Climate Hazards Center, University of California, Santa Barbara, Climate Hazards Group InfraRed
Precipitation with Station data (https://www.chc.ucsb.edu/data/chirps). CHIRPS is in the public domain as registered with
Creative Commons. Reference: Funk, C. et al. (2015) The climate hazards infrared precipitation with stations, a new
environmental record for monitoring extremes. Scientific Data, 2, 150066.

**ERA5-Land.** Copernicus Climate Change Service (C3S), ERA5-Land reanalysis (https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land),
used for evaporation, potential evaporation, air temperature, wind and surface pressure. Licence: CC-BY 4.0, with
acknowledgement of the Copernicus Climate Change Service. Reference: Muñoz-Sabater, J. et al. (2021) ERA5-Land: a
state-of-the-art global reanalysis dataset for land applications. Earth System Science Data, 13, 4349-4383.

**EOT20 ocean tide model.** DGFI-TUM, EOT20 global empirical ocean tide model (https://doi.org/10.17882/79489), used for the
daily tidal range at the river mouth. Licence: CC BY 4.0. Reference: Hart-Davis, M. G. et al. (2021) EOT20: a global ocean
tide model from multi-mission satellite altimetry. Earth System Science Data, 13, 3869-3884.

**GRDC observed discharge: removed.** The original extraction also held the column `old_matrix_discharge_grdc_obs_m3s`:
observed daily discharge at Gouloumbou from the Global Runoff Data Centre (GRDC, Koblenz), 1981 to 1989. It was used
only to check the date alignment and level of GloFAS discharge, and by no model. Because the GRDC data policy restricts
passing the data on to third parties, the column has been removed from both copies of `drivers_extracted.csv.gz` in
this artefact; every other column and value is unchanged. Without it, the driver table step prints one line and skips
that check. The GRDC data can be requested from the GRDC (https://grdc.bafg.de).

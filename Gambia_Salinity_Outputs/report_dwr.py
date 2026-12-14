import sys, json
sys.path.insert(0, sys.argv[1])
from pdfkit import *
R = json.load(open(sys.argv[2], encoding="utf8"))
figs = sys.argv[4]
s = []
s += [P("Salinity in the River Gambia: findings so far from the DWR sensor records", "title"),
      P("A progress report for the Department of Water Resources, The Gambia. Prepared by Wally S Jatta as part of MSc dissertation research. November 2026. DRAFT for review.", "sub")]
s += [P("Summary", "h1"),
      P("This report shares what has been learned so far from the 15 minute sensor records that the Department kindly provided. The research aims to forecast salinity at eight stations 1, 7, 14 and 30 days ahead, to support early warning for water users. "
        "The results here are from the first four years of the record (June 2014 to May 2018). They are provisional, and the final test of the forecasts has not yet been carried out."),
      bullets(R["dwr_key"])]

s += [P("What was done", "h1"),
      P("About 801,000 sensor readings from eight river stations, from Banjul Harbour to Basse, were quality checked. Salinity was recalculated from conductivity and water temperature using the international PSS-78 method, because the supplied salinity column stops near 2 and is empty at Bansang and Basse. "
        "One value per station per day was taken at the day's highest water level, which is close to high water slack and shows the daily peak that matters to water users. This produced 7,645 usable station days. "
        "These were combined with river discharge (GloFAS), basin rainfall (CHIRPS), evaporation and wind (ERA5-Land) and tide (EOT20). Simple reference forecasts were then compared with statistical and machine learning models."),
      table(["Station", "km from Banjul", "Usable sensor years", "Highest daily value", "Character"], [
          ["Banjul Harbour", "0", "2016, 2020", "34.87 (February to April 2016 left out, see below)", "Marine"],
          ["Tendaba", "107.5", "2015 to 2016", "28.51", "Strong seasonal change"],
          ["Ballingho", "122.7", "2015 to 2019", "30.02", "Strong seasonal change"],
          ["Pakaliba", "171.7", "2014 to 2018", "18.55", "Seasonally salty"],
          ["Kaur", "198.1", "2015 to 2019", "14.32", "Seasonally salty"],
          ["Kuntaur", "253.7", "2015 to 2019", "2.87", "Near the limit of intrusion"],
          ["Bansang", "308.9", "2014 to 2017", "0.22", "Fresh"],
          ["Basse", "395.0", "2015 to 2016", "0.03", "Fresh"],
      ], [34, 24, 34, 42, 36]),
      P("Highest daily values are for June 2014 to May 2018, in practical salinity units.", "note")]

s += [P("How salinity behaves through the year", "h1"),
      P("Salinity rises through the dry season and peaks in June or July, just before the river rises, at Tendaba, Ballingho, Pakaliba, Kaur and Kuntaur. It then falls very quickly. At Ballingho the monthly median falls from 22.68 in July to 0.23 in September. The river is flushed in August to October, when flow is highest.")]
if R.get("fig_season"):
    s += [Image(figs + "/" + R["fig_season"], width=170 * mm, height=68 * mm), P("Monthly median salinity at each station, June 2014 to May 2018. Each panel has its own scale.", "note")]
s += [P("How far the salt reaches", "h1"),
      P("The position of the salt front was estimated by interpolating between two neighbouring stations that both reported that day. Each year the 0.5 psu front, the edge of fresh water, reached between 267 and 300 km from Banjul, and moved up to 191 km between seasons. The 5 psu front reached between 223 and 238 km and moved 77 to 188 km. "
        "These are estimates only, because the stations are typically 50 km apart and in places over 130 km apart. Four years is too short to say whether the front is advancing inland. The tests gave no clear trend."),
      ]
if R.get("fig_front"):
    s += [Image(figs + "/" + R["fig_front"], width=170 * mm, height=59 * mm), P("Estimated front position on days when two stations bracket the threshold. Gaps are days when they do not.", "note")]

s += [P("How well can salinity be forecast?", "h1"),
      P(R["dwr_forecast_intro"]),
      table(R["dwr_table_head"], R["dwr_table"], R["dwr_table_w"]),
      P("Error is the root mean square error in salinity units, on validation years June 2016 to May 2018. Lower is better.", "note"),
      bullets(R["dwr_forecast_points"])]

s += [P("Data points where the Department's help would be valuable", "h1"),
      P("The checks raised several questions that only the Department can answer. Most values were kept as supplied and flagged. Two changes were made: rows where conductivity equals TDS were divided by 0.64, and Banjul Harbour from February to April 2016 was left out as sensor drift."),
      table(["Station and period", "What the data show", "Question for DWR"], [
          ["Ballingho, Kaur, Kuntaur, 2019", "From about May 2019 the Specific Conductivity export holds the same numbers as TDS (24,469 rows in all where the two are equal). Calculated salinity is then far too low, up to about 11 below the supplied value. Dividing these values by 0.64 brings them to within about 0.06 of the supplied salinity, so this was done in the analysis.", "Was the export or the sensor setting changed in 2019? Can the true conductivity be recovered?"],
          ["Pakaliba, from 2016", "The daily water level range falls from about 0.5 m to about 0.01 m, so the sensor appears to stop tracking the tide. 725 days are affected.", "Was the level sensor faulty or moved? Is there a better level record?"],
          ["Banjul Harbour, February to April 2016", "Calculated salinity rises to about 45 to 49, above normal sea water. The supplied salinity is blank in March and April, and 742 records in February exceed 39. Conductivity rises each month from 56.7 to 68.7 mS/cm, so these three months (86 days) were left out of the analysis as sensor drift.", "Was the sensor drifting or being serviced in this period?"],
          ["Tendaba, April to June 2016", "TDS reads zero for 47 days at high water.", "Was the instrument out of service?"],
          ["Bansang", "Salinity is low, as expected, but highest in January and with a small rise over time, which does not look like sea salt.", "Is there a local source, or a known sensor drift?"],
          ["Ballingho, 2018", "The supplied salinity goes down to 0.08, while elsewhere it stops near 2.00.", "Did the processing or software change?"],
          ["All stations", "Our PSS-78 values differ slightly from the supplied salinity, typically by 0.05.", "Which formula or instrument setting produced the supplied values?"],
      ], [38, 78, 54])]

s += [P("Suggestions for monitoring", "h1"),
      bullets([
          "Restoring continuous sensors, especially around Kaur and Kuntaur, would give the greatest value, because this is where the front moves in the dry season. No continuous record exists after March 2020.",
          "An extra station between Pakaliba and Bansang, or between Banjul and Tendaba, would narrow the largest gaps in locating the front.",
          "Water level and conductivity checks at each visit would catch faults such as those above sooner.",
          "A record of sensor servicing dates would help separate faults from real changes.",
      ])]

s += [P("Next steps", "h1"),
      P("The remaining research will test deep learning models, then score all models once on two held back periods: June 2018 to March 2020 and the 2023 to 2026 field visits. The trend analysis will then be repeated on the full record. The final results will be shared with the Department, and all DWR data will be returned after the research, as agreed."),
      P("Limits of this report", "h2"),
      P("Results are provisional and rest on only two validation years. Basse could not be tested, and Banjul was scored only against persistence. Global discharge estimates overstate gauged flow at Gouloumbou by about a third, based on comparison up to 1989. None of this should be used for operational decisions yet."),
      P("Acknowledgement", "h2"),
      P("This work would not be possible without the records and support of the Department of Water Resources.")]
build(sys.argv[3], s, "River Gambia salinity: progress report for DWR (draft)", "Wally S Jatta")

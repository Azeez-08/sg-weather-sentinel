## Key findings
- The log had 15 duplicate readings, 15 impossible values, 62 stuck temperature readings and 66 missing readings. All were found and handled before the analysis.
- The z-score found 1,033 anomalous readings, which form 52 episodes.
- 12/11 05:30-06:30: a squall line crossed Singapore from Tuas to Changi in about 60 minutes, at about 39 km/h.
- 14/11: unusually high pressure and strong wind affected all six stations from about 05:00 until the end of the data.

## Early-warning performance
- The model warned all 17 test episodes, with a median of 30 minutes' notice.
- 17 of the 22 early-warning alerts came true within 60 minutes, and 5 did not.
- At threshold 0.30, precision is 0.68 and recall is 0.94. The simple hand rule reaches only 0.24 and 0.61.

## Recommendations
- Send alerts to the duty officers responsible for each station, so people get only the ones they need.
- Keep the threshold at 0.30. It was chosen on validation days, and missing a storm is worse than an extra message.
- Keep the 60-minute cooldown. It cuts the number of alerts from 95 to 41.

## Limitations
- The z-score missed all 15 critical heat alarms, because it does not account for the time of day.
- The model depends on satellite signs of storms, so slow pressure changes get only weak warnings.
- The data is simulated and covers only 14 days. Real use would need months of real data and testing in different seasons.
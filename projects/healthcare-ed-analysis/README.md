# Emergency Department Performance in Sweden
**Healthcare analytics case study | Helen Barmazyar | Python · Pandas · SQL · Matplotlib**

## Project overview
How did reported emergency department (ED) visits and waiting times change in Västra Götaland relative to Sweden between 2022 and 2025? This AI-assisted portfolio learning project uses official aggregate statistics to explore operational indicators, not to assess clinical care or establish causes.

## Highlights
| Reported 2025 indicator | Västra Götaland | Sweden |
|---|---:|---:|
| ED visits | 265,289 | 1,868,325 |
| Median time to doctor | 89 min | 61 min |
| 90th percentile time to doctor | 316 min | 236 min |
| Median total ED stay | 282 min | 256 min |
| 90th percentile total ED stay | 628 min | 556 min |

- Annual median time-to-doctor gap widened from 14 minutes (2022) to 28 minutes (2025).
- In all 48 matched months, Västra Götaland's reported median time to doctor exceeded the national median.
- The region's recorded visit count fell by 6.7% between 2022 and 2025, while its median wait rose. This is a descriptive finding, not evidence that volume changes caused waits.

![Annual reported median waiting time in minutes](charts/annual_wait.png)

![Monthly reported median waiting time in minutes](charts/monthly_wait.png)

## Data provenance and scope
Source: Socialstyrelsen, [Statistikdatabas för akutmottagningar, väntetider och besök](https://sdb.socialstyrelsen.se/if_avt_manad/), accessed 16 Dec 2026 at 11:06 Sweden time. Exact timestamps and query selections: [annual](data/annual_query.json) and [monthly](data/monthly_query.json). The original result-table values are transcribed programmatically from the public source into [ed_source_values.csv](data/ed_source_values.csv). Age 19+, both sexes, all visits in covered hospital-based somatic emergency departments. 2026 is excluded because its statistics were provisional at retrieval. The dataset contains aggregate statistics, not individual patient records.

- Annual: all 21 regions and national aggregate, 2022–2025 (88 rows).
- Monthly: Västra Götaland and national aggregate, Jan 2022–Dec 2025 (96 rows).
- Total: 184 geography-period observations. Do not combine annual and monthly totals, or add regions to the national aggregate.
- The three Västernorrland annual rows for 2022–2024 lack median and P90 wait-to-doctor (six unavailable values). They are preserved as null; the two focus geographies have complete indicators.
- Annual medians and percentiles are direct official figures, not averages of monthly percentiles. P90 means approximately 90% of observations are at or below that reported value.

## Data dictionary
| Field | Meaning |
|---|---|
| period_type | annual or monthly |
| year | Calendar year |
| month | Calendar month 1–12; intentionally blank for annual |
| area | Sweden (national aggregate) or Swedish region |
| visits | Number of reported eligible ED visits; not unique patients |
| median_wait_min | Median time to doctor, minutes |
| p90_wait_min | 90th-percentile time to doctor, minutes |
| median_stay_min | Median total ED stay, minutes |
| p90_stay_min | 90th-percentile total ED stay, minutes |

## Reproduce the analysis
1. Download or clone this project and open its directory.
2. Install Python dependencies: `python -m pip install -r requirements.txt`.
3. Open and run [sweden_ed_analysis.ipynb](sweden_ed_analysis.ipynb) in Jupyter or VS Code, using the project folder as the working directory. All eight code cells were executed and outputs saved. The included source CSV is enough; no internet is required to run analysis.
4. To refresh the data from Socialstyrelsen, run `python download_data.py` (it retrieves the same public table selections), then run the notebook again. Later revisions may change numbers.
5. [analysis.sql](analysis.sql) is the SQLite CTE/JOIN query executed in the notebook.
6. [Sweden_ED_2022_2025.csv](data/Sweden_ED_2022_2025.csv) is the clean, Power BI-ready table. [Annual comparison](data/annual_comparison.csv) and [monthly comparison](data/monthly_comparison.csv) contain derived results.

## Quality assurance
Unique composite keys, valid numeric indicators, nonnegative values and percentile order are validated; the monthly visit sums reconcile exactly to the corresponding eight national and regional annual counts. A Pandas pivot independently checks the SQL wait-gap result.

## Limitations and future work
National statistics include Västra Götaland. Differences may reflect coverage, reporting, triage, age/case mix, hospital organization and capacity. These aggregates do not measure clinical quality, individual waits, staff productivity, or causal drivers. Investigate reporting completeness and authorized hospital-level arrival, acuity and staffing data before proposing operational changes. No real patient information is included.

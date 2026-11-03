# Cigarette Smoking and Sleep Patterns Among U.S. Adults

A descriptive statistical analysis of cigarette smoking status and usual weekday sleep duration among U.S. adults aged 20 and older, using the National Health and Nutrition Examination Survey (NHANES), August 2021–August 2023.

## Research Question

Do current cigarette smokers report different average weekday sleep durations than adults who do not currently smoke?

The primary comparison is between current smokers and non-current smokers. Non-current smokers include former smokers and adults who have not smoked at least 100 cigarettes in their lifetime.

## Phase 1 — Descriptive Analysis

**Status:** Completed

Phase 1 includes data preparation and cleaning, participant-selection documentation, descriptive statistics, frequency distributions, four statistical visualizations, weighted and unweighted comparisons, and sensitivity analyses.

The final analytical sample contains **7,615 adults**, including 1,131 current smokers and 6,484 non-current smokers.

| Measure | Current smokers | Non-current smokers |
|---|---:|---:|
| Participants | 1,131 | 6,484 |
| Unweighted mean sleep duration | 7.56 hours | 7.74 hours |
| Interview-weighted mean sleep duration | 7.53 hours | 7.72 hours |
| Median sleep duration | 7.50 hours | 8.00 hours |

Current smokers reported approximately 11 minutes less average weekday sleep in the weighted descriptive comparison. These results do not establish statistical significance or causation.

## Data Sources

The project uses publicly available NHANES August 2021–August 2023 data from the CDC's National Center for Health Statistics.

| File | Description |
|---|---|
| `DEMO_L.xpt` | Demographic variables and survey weights |
| `SMQ_L.xpt` | Cigarette smoking questionnaire |
| `SLQ_L.xpt` | Sleep questionnaire |
| `SMQFAM_L.xpt` | Household smoking questionnaire |
| `SMQRTU_L.xpt` | Recent tobacco-use questionnaire |

The primary analysis combines `DEMO_L`, `SMQ_L`, and `SLQ_L` using the unique participant identifier `SEQN`. The other two files were examined during exploration.

The original datasets were downloaded on November 2, 2026, in SAS Transport (`.xpt`) format and preserved without modification.

### Official Documentation

- [Demographics and Sample Weights](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm)
- [Cigarette Smoking](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm)
- [Sleep Disorders](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm)
- [Household Smoking](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQFAM_L.htm)
- [Recent Tobacco Use](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQRTU_L.htm)
- [NHANES Analytic Guidelines](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023)

## Repository Structure

```text
.
├── data/                   # Original NHANES datasets (stored locally)
├── notebooks/
│   └── data_exploration.ipynb
├── figures/                # Four statistical figures
├── reports/
│   ├── phase1/
│   │   ├── Phase_1.md
│   │   └── Phase_1.pdf
│   └── tables/
│       ├── sleep_descriptive_statistics.csv
│       └── smoking_weighted_proportions.csv
├── src/
├── PROJECT_CARD.md
├── README.md
└── requirements.txt
```

## Reproducing the Analysis

1. Clone or download this repository.
2. Create a Python virtual environment.
3. Install the dependencies listed in `requirements.txt`.
4. Download the five NHANES datasets from the official CDC sources listed above.
5. Place the downloaded `.xpt` files inside the `data/` directory.
6. Open `notebooks/data_exploration.ipynb` in VS Code or Jupyter and run the analysis cells in order.

The raw datasets are not intended to be committed to the public GitHub repository.

For the completed descriptive results, see the PDF in `reports/phase1/`.

## Statistical Methods

The analysis uses descriptive statistics, including means, medians, standard deviations, quartiles, interquartile ranges, and frequency distributions.

Interview sampling weights (`WTINT2YR`) are used for selected weighted estimates. NHANES masked strata (`SDMVSTRA`) and primary sampling units (`SDMVPSU`) are documented, but design-adjusted confidence intervals and statistical significance tests are not calculated in Phase 1.

The analysis also examines the sensitivity of results to boundary-coded sleep durations and top-coded cigarette-consumption observations.

## Limitations

NHANES is an observational survey, and the smoking and sleep variables are self-reported. The analysis does not adjust for potential confounding factors or establish causation.

Additional sample exclusions may affect the interpretation of weighted estimates. See the Phase 1 report for the full discussion.

## Project Documentation

- `PROJECT_CARD.md` — Research questions, variables, study population, and analytical scope.
- `notebooks/data_exploration.ipynb` — Data preparation and statistical exploration.
- `reports/phase1/Phase_1.pdf` — Phase 1 statistical report.
- `reports/tables/` — Exported descriptive-statistics tables.

Future phases may include formal statistical inference and regression analysis with appropriate treatment of the NHANES sampling design.

https://github.com/ParminNrz/Stats-Project
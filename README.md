# Cigarette Smoking and Sleep Patterns Among U.S. Adults

**Do current cigarette smokers report different average weekday sleep durations than adults who do not currently smoke?**

In the August 2021–August 2023 National Health and Nutrition Examination Survey (NHANES), current smokers reported **about 11 fewer minutes of weekday sleep** on average after interview weighting. They also reported fewer than seven hours of sleep more often. The analysis covers U.S. adults aged 20 or older with usable smoking and sleep responses.

## Project Overview

| Phase | Notebook | Report | Outputs |
|---|---|---|---|
| 1 | [Descriptive analysis](notebooks/01_data_exploration.ipynb) | [PDF](reports/phase1/phase1.pdf) · [Source](reports/phase1/Phase_1.md) | [4 figures](figures/phase1/) · [2 tables](reports/tables/phase1/) |
| 2 | [Probability and distributions](notebooks/02_probability.ipynb) | [PDF](reports/phase2/phase2.pdf) · [Source](reports/phase2/Phase_2.md) | [10 figures](figures/phase2/) · [17 tables](reports/tables/phase2/) |
| 3 | [Sampling and inference](notebooks/03_inference.ipynb) | [PDF](reports/phase3/phase3.pdf) · [Source](reports/phase3/Phase_3.md) | [5 figures](figures/phase3/) · [8 tables](reports/tables/phase3/) |

All three notebooks run independently. The [project card](PROJECT_CARD.md) records the primary question and the secondary analyses. The two-group comparisons use **current minus non-current**. We calculate all differences before rounding.

## Phase 1 — Descriptive Analysis

We linked the demographic, smoking, and sleep interviews by participant ID (`SEQN`). Of 7,809 adults aged 20 or older, 29 had unknown smoking status, 96 more had missing weekday sleep, and 69 reported sleep in open-ended categories. This left **7,615 adults** with recorded sleep from 3 to 13.5 hours.

Current smokers reported at least 100 lifetime cigarettes and now smoked every day or some days. The non-current group combines 2,008 former smokers and 4,476 adults who had smoked fewer than 100 lifetime cigarettes.

| Measure | Current smokers | Non-current smokers |
|---|---:|---:|
| Participants | 1,131 | 6,484 |
| Unweighted mean sleep duration | 7.56 hours | 7.74 hours |
| Interview-weighted mean sleep duration | 7.53 hours | 7.72 hours |
| Median sleep duration | 7.50 hours | 8.00 hours |

The [sleep distributions](figures/phase1/sleep_duration_density_by_smoking.png) overlap substantially. Individual sleep duration varied more among current smokers, with a sample standard deviation of 1.72 hours compared with 1.47 hours among non-current smokers. Phase 1 also checked how the grouped sleep responses and the upper limit on cigarette counts affected the summaries.

## Phase 2 — Probability and Distributions

**How often did each group report short sleep?** We defined short sleep as fewer than seven hours on a usual weekday or workday.

| Smoking status | Adults reporting short sleep | Unweighted percentage | Interview-weighted percentage |
|---|---:|---:|---:|
| Current | 320 of 1,131 | 28.29% | 28.24% |
| Non-current | 1,282 of 6,484 | 19.77% | 19.56% |
| All adults in the sample | 1,602 of 7,615 | 21.04% | 20.81% |

The [difference in short-sleep rates](reports/tables/phase2/current_minus_noncurrent.csv) was **8.52 percentage points** without weights and **8.68 percentage points** with interview weights. Current smokers also reported short sleep more often within each of the [three age groups](figures/phase2/age_conditional_sleep.png).

### Conditional Probability and Bayes’ Rule

The same 320 adults appear in two different calculations. Among current smokers, 320 of 1,131 reported short sleep (28.29%). Among short sleepers, 320 of 1,602 were current smokers (19.98%). Bayes’ rule reproduces the second percentage from the first. In the [unweighted sample](reports/tables/phase2/event_counts.csv), 4.20% of adults met both conditions, compared with 3.12% under independence.

### Distribution Checks

- **Bernoulli and binomial models.** We coded each event as 0 or 1. Across 304 shuffled groups of 25 adults, the [mean count of short sleepers](figures/phase2/binomial_comparison.png) was 5.257, close to the binomial prediction of 5.259. Ten groups had at least ten short sleepers, compared with 7.39 expected.
- **Normal model.** The [histograms](figures/phase2/sleep_histograms.png) and [Q–Q plot](figures/phase2/sleep_qq.png) show clustering at whole hours and departures from the normal curve in the tails. The fitted curve put 31.84% below seven hours, well above the observed 21.04%.
- **Smoking intensity.** Among 1,110 current smokers with both measurements, the [covariance](reports/tables/phase2/sleep_intensity_covariance.csv) was −0.605 hours × cigarettes per smoking day. The [scatterplot](figures/phase2/sleep_intensity.png) shows considerable variation in sleep at the same reported cigarette count.

## Phase 3 — Sampling, Estimation, and Hypothesis Testing

**How precise are the weighted differences?** The analysis used NHANES interview weights (`WTINT2YR`), 15 masked strata (`SDMVSTRA`), and 30 primary sampling units, or PSUs (`SDMVPSU`). We kept the full interview sample for the survey calculations and estimated outcomes for the eligible groups. Taylor linearization supplied standard errors for two-sided t tests with 15 design degrees of freedom.

| Outcome | Weighted difference | 95% confidence interval | Two-sided p-value |
|---|---:|---:|---:|
| Mean weekday sleep, primary | −10.99 minutes | −20.50 to −1.49 minutes | 0.0263 |
| Short-sleep rate, exploratory | +8.68 percentage points | +3.93 to +13.43 percentage points | 0.00144 |

The [primary comparison](reports/tables/phase3/tests_and_ci.csv) provides evidence of a difference in mean weekday sleep at the 5% level. The interval is consistent with current smokers reporting **1.49 to 20.50 fewer minutes** on average. The secondary short-sleep question was added after Phase 1.

### Three-Group Comparison (One-Way ANOVA Equivalent)

Section 3.7 of the [Phase 3 notebook](notebooks/03_inference.ipynb) separates former and never-established smokers. The [survey Wald F test](reports/tables/phase3/three_group_anova.csv) evaluates whether average weekday sleep is equal across all three groups, accounting for interview weights, strata and shared PSUs.

| Smoking status | Adults | Weighted mean sleep | 95% confidence interval |
|---|---:|---:|---:|
| Current | 1,131 | 7.534 hours | 7.395 to 7.673 |
| Former | 2,008 | 7.749 hours | 7.650 to 7.848 |
| Never-established | 4,476 | 7.705 hours | 7.665 to 7.745 |

**F(2, 15) = 3.052, p = 0.0772.** At the 5% level, this exploratory test provides insufficient evidence to reject equal means. The primary test above asks a different question by pooling the last two groups. Both [planned differences](reports/tables/phase3/three_group_contrasts.csv) against never-established smokers have Bonferroni-adjusted intervals that include zero.

[Group estimates](reports/tables/phase3/three_group_means.csv) · [Assumption checks](figures/phase3/three_group_checks.png) · [Means and differences with confidence intervals](figures/phase3/three_group_comparison.png)

### Additional Analyses

- **Sampling variability.** A [simulation](figures/phase3/sampling_distribution.png) drew 2,000 independent samples at each size from the observed sleep values. Increasing the sample size from 50 to 200 approximately halved the standard error of the mean, from 0.215 to 0.109 hours. The survey intervals above account for clustering and stratification separately.
- **Cigarette consumption.** Dropping the sleep requirement increased the sample from 1,110 complete pairs to 1,159 adult current smokers with a valid cigarette count. The weighted mean was 11.53 cigarettes per smoking day. A [Rao–Wu rescaled bootstrap](reports/tables/phase3/bootstrap_comparison.csv) resampled PSUs within strata 5,000 times and gave a 95% percentile interval of 10.65 to 12.37 cigarettes per smoking day.

**Course review.** The [Phase 3 report](reports/phase3/Phase_3.md#sources-and-reproducibility) documents the survey methods and references. No course template was available. The bootstrap and three-group test still need course review.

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

## Reproducing the Analysis

1. Follow the [data guide](data/README.md) to restore the original files in `data/`. Phase 1 reads all five XPT files. Phases 2 and 3 need only `DEMO_L.xpt`, `SMQ_L.xpt`, and `SLQ_L.xpt`. Keep raw files and participant extracts out of Git and the course archive.
2. Install the [pinned packages](requirements.txt) from the project root. The verified environment uses Python 3.14.5. For a new environment in PowerShell, run

   ```powershell
   py -3.14 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Open the numbered notebooks in VS Code or Jupyter and select the project kernel. For each notebook, restart the kernel and choose **Run All**. The project root and `notebooks/` both work as starting directories.
4. Check the [sample counts](reports/tables/phase2/sample_flow.csv) and the output totals in the overview. Phase 2, Section 7.2 lists all ten PNGs written during that run. Phase 3 saves the comparisons in [tests_and_ci.csv](reports/tables/phase3/tests_and_ci.csv). The notebooks regenerate figures and tables. The report PDFs are separate exports.

| Random step | NumPy seed |
|---|---:|
| Phase 2 shuffle into groups of 25 | 2026 |
| Phase 3 independent sampling experiment | 1405 |
| Phase 3 rescaled PSU bootstrap | 2027 |

## Repository Structure

| Location | Contents |
|---|---|
| [data/](data/README.md) | Source files, selection criteria, and instructions for restoring local inputs |
| [docs/](docs/) | [Variable notes](docs/extradata.md) and [phase plan](docs/phaseplan.md) |
| [notebooks/](notebooks/) | One Jupyter notebook per phase |
| [src/prepare.py](src/prepare.py) | Shared interview data preparation and sample definitions |
| [figures/](figures/) | PNG charts grouped by phase |
| [reports/](reports/) | Editable Markdown reports and PDF exports in each phase folder |
| [reports/tables/](reports/tables/) | Aggregate CSV tables grouped by phase |

## Limitations and Next Steps

NHANES records self-reported smoking and sleep at one point in time. Rounding, missing responses, and the exclusion of grouped sleep values may affect the estimates. Interview weights and survey standard errors account for features of the sampling design. Differences in age, health, or work schedules could still contribute to the observed associations. These results cannot establish causation.

Phase 4 will examine correlation and regression. Phase 5 will check robustness and bring the findings together.

[GitHub repository](https://github.com/ParminNrz/Stats-Project)

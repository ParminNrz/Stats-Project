# Project Card

## 1. Project Information

**Project Title:** Cigarette Smoking and Sleep Patterns Among U.S. Adults

**Project Path:** Path A — NHANES August 2021–August 2023

**Data Source:** National Health and Nutrition Examination Survey (NHANES), conducted by the CDC's National Center for Health Statistics (NCHS).

**Study Period:** August 2021–August 2023

**Project Status:** Phases 1 to 3 analyzed locally. The Phase 3 survey methods are documented for course review.

**Primary Research Question:** Do current cigarette smokers report different average weekday sleep durations than adults who do not currently smoke?

**Unit of Observation:** Individual NHANES participant, identified by `SEQN`.

### Data Files

Five NHANES datasets were downloaded and examined:

| Dataset | Description | Phase 1 Use |
|---|---|---|
| `DEMO_L.xpt` | Demographic information and survey weights | Primary analysis |
| `SMQ_L.xpt` | Cigarette smoking questionnaire | Primary analysis |
| `SLQ_L.xpt` | Sleep questionnaire | Primary analysis |
| `SMQFAM_L.xpt` | Household smoking questionnaire | Exploratory review |
| `SMQRTU_L.xpt` | Recent tobacco-use questionnaire | Exploratory review |

The primary analytical dataset was constructed by merging `DEMO_L`, `SMQ_L`, and `SLQ_L` using `SEQN`.

The original datasets were preserved without modification.

## 2. Research Questions

### Primary Research Question

Is current cigarette smoking associated with differences in usual weekday or workday sleep duration among U.S. adults aged 20 years and older?

The Phase 1 analysis compares current smokers with non-current smokers, combining former smokers and never-established smokers into the latter group.

### Secondary Research Questions

The broader project may investigate:

1. Whether cigarette consumption per smoking day is associated with weekday sleep duration among current smokers.
2. Whether current smokers and non-current smokers differ in their usual sleep and wake times.
3. Whether the relationship between smoking status and sleep duration varies across age groups or between sexes.
4. Whether household smoking conditions and other tobacco-use characteristics are associated with sleep patterns.

Phase 1 summarizes cigarette consumption and menthol cigarette use descriptively. The other secondary questions remain available for later phases.

After Phase 1, the project added a secondary comparison of the share reporting fewer than seven hours of weekday sleep. The original two-sided question about average hours remains primary. Differences throughout use current minus non-current.

### Research Design

The primary research question is comparative and associational.

The study uses observational, cross-sectional survey data. Therefore, observed differences cannot establish that cigarette smoking causes changes in sleep duration.

## 3. Study Population and Participant Selection

### Target Population

The intended target population is the civilian, noninstitutionalized population of the United States aged 20 years and older during the survey period.

### Unit of Observation

The unit of observation is an individual participant. Records from the relevant questionnaire files were matched using `SEQN`, with one analytical record per participant.

### Inclusion Criteria

Participants were included in the primary analysis if they:

- Were aged 20 years or older.
- Had sufficient information to classify smoking status.
- Had a usable usual weekday or workday sleep-duration response.
- Did not have a boundary-coded sleep-duration response in the primary analysis.

### Exclusion Criteria

Participants were excluded for being younger than 20 years, having an unknown smoking classification, having an unavailable weekday sleep duration, or having a boundary-coded sleep duration.

Boundary-coded values were retained in a separate sensitivity analysis.

### Participant-Selection Results

| Selection Stage | Participants Remaining | Excluded |
|---|---:|---:|
| Original NHANES sample | 11,933 | — |
| Age 20 years or older | 7,809 | 4,124 |
| Known smoking status | 7,780 | 29 |
| Available weekday sleep duration | 7,684 | 96 |
| Final analytical sample | **7,615** | 69 |

All counts are unweighted.

The final sample consisted of:

| Smoking Category | Participants |
|---|---:|
| Never-established smokers | 4,476 |
| Former smokers | 2,008 |
| Current smokers | 1,131 |
| **Total** | **7,615** |

For the primary analysis, former and never-established smokers were combined into a non-current group of 6,484 participants.

## 4. Study Variables and Measurement Scales

### 4.1 Primary Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Current cigarette smoking status | Derived from `SMQ020` and `SMQ040` | Categorical | Nominal | Primary explanatory variable |
| Weekday sleep duration | `SLD012` | Quantitative | Ratio | Primary response variable |

### 4.2 Smoking Behavior and Intensity

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Lifetime cigarette smoking history | `SMQ020` | Categorical | Nominal | Smoking classification |
| Current smoking frequency | `SMQ040` | Categorical | Ordinal | Smoking classification |
| Cigarettes per smoking day | `SMD650` | Quantitative count | Ratio | Secondary descriptive variable |
| Smoking days in previous 30 days | `SMD641` | Quantitative count | Ratio | Future exploratory variable |
| Menthol cigarette use | `SMD100MN` | Categorical | Nominal | Secondary descriptive variable |

Cigarette consumption and menthol use were summarized in Phase 1 among eligible current smokers.

Smoking-frequency relationships with sleep duration remain topics for later analysis.

### 4.3 Household Smoking Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Number of household tobacco smokers | `SMD460` | Categorical (0, 1, 2+) | Ordinal | Future exploratory variable |
| Number smoking inside the home | `SMD470` | Categorical (0, 1, 2+) | Ordinal | Future exploratory variable |

These variables come from the household smoking questionnaire. They describe reported household smoking conditions rather than an individual's directly measured secondhand-smoke exposure.

The grouped values and questionnaire skip patterns require appropriate handling before further statistical analysis.

### 4.4 Sleep Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Weekday sleep duration | `SLD012` | Quantitative | Ratio | Primary response variable |
| Weekend sleep duration | `SLD013` | Quantitative | Ratio | Future secondary response variable |
| Weekday sleep time | `SLQ300` | Time of day | Circular time | Future secondary outcome |
| Weekday wake time | `SLQ310` | Time of day | Circular time | Future secondary outcome |
| Weekend sleep time | `SLQ320` | Time of day | Circular time | Future secondary outcome |
| Weekend wake time | `SLQ330` | Time of day | Circular time | Future secondary outcome |

The primary sleep-duration measure is derived from reported usual sleep and wake times and rounded to half-hour increments.

Published boundary codes of 2 and 14 represent less than 3 hours and 14 hours or more, respectively.

### 4.5 Demographic and Survey-Design Variables

| Variable | NHANES Code | Role |
|---|---|---|
| Age | `RIDAGEYR` | Eligibility and potential confounder |
| Sex | `RIAGENDR` | Potential confounder |
| Education | `DMDEDUC2` | Potential confounder |
| Income-to-poverty ratio | `INDFMPIR` | Potential confounder |
| Interview sampling weight | `WTINT2YR` | Weighted descriptive estimates |
| Masked survey stratum | `SDMVSTRA` | Complex survey design |
| Masked primary sampling unit | `SDMVPSU` | Complex survey design |

Demographic adjustment and survey-design-adjusted statistical inference were not performed in Phase 1.

### 4.6 Smoking Status Classification

Smoking status was derived using `SMQ020` and `SMQ040`:

- **Current smokers:** Smoked at least 100 lifetime cigarettes and currently smoke every day or some days.
- **Former smokers:** Smoked at least 100 lifetime cigarettes but currently do not smoke.
- **Never-established smokers:** Have not smoked at least 100 lifetime cigarettes.

Participants whose smoking status could not be reliably classified were excluded from the primary analytical sample.

### 4.7 Missing Data and Analytical Scope

Questionnaire skip patterns were distinguished from refusals, unknown answers, and missing measurements.

Missing values in optional demographic variables did not automatically exclude participants from the main sleep comparison.

The smoking-intensity and menthol summaries used the broader sample of 1,183 age-eligible current smokers before the sleep-data restrictions, rather than the 1,131 current smokers in the final sleep-comparison sample.

## 5. Statistical Methods and Phase 1 Findings

### 5.1 Descriptive Methods

Phase 1 included frequency distributions, means, medians, standard deviations, first and third quartiles, interquartile ranges, and graphical comparisons.

Four statistical visualizations were created:

1. Weekday sleep-duration boxplot by smoking status.
2. Histogram of weekday sleep duration.
3. Smoking-status frequency bar chart.
4. Sleep-duration density curves by smoking status.

### 5.2 Sleep Duration Results

| Statistic | Current Smokers | Non-current Smokers |
|---|---:|---:|
| Participants | 1,131 | 6,484 |
| Unweighted mean (hours) | 7.56 | 7.74 |
| Interview-weighted mean (hours) | 7.53 | 7.72 |
| Median (hours) | 7.50 | 8.00 |
| Standard deviation (hours) | 1.72 | 1.47 |
| First quartile (hours) | 6.50 | 7.00 |
| Third quartile (hours) | 8.50 | 8.50 |
| IQR (hours) | 2.00 | 1.50 |

Current smokers reported approximately 11 minutes less average weekday sleep in the interview-weighted comparison.

They also showed greater variability in reported sleep duration.

These differences are descriptive and have not been subjected to formal significance testing.

### 5.3 Cigarette Consumption and Menthol Use

Among 1,183 age-eligible current smokers, 1,159 had valid cigarette-consumption responses.

The unweighted mean consumption was 11.61 cigarettes per smoking day, with a median of 10 and an IQR of 15.

Among 1,165 current smokers with usable menthol-use responses, 456 (39.14%) reported menthol cigarettes and 709 (60.86%) reported non-menthol cigarettes.

These supplementary results are unweighted.

### 5.4 Survey Sampling and Weights

NHANES uses a stratified, multistage, clustered sampling design.

For the final analytical sample:

- All 7,615 participants had positive interview sampling weights.
- There were 15 represented masked strata.
- There were 30 represented stratum–PSU combinations.
- `WTINT2YR` was used for weighted sleep means and smoking-group proportions.

Design-adjusted standard errors and confidence intervals were not calculated in Phase 1.

Because the analytical sample includes additional exclusions, the weighted descriptive results should not automatically be treated as definitive national estimates.

### 5.5 Sensitivity Analyses

Two sensitivity analyses were completed.

**Boundary-coded sleep values:** Including 69 observations coded as less than 3 hours or 14 hours or more increased the sample to 7,684 adults. The direction of the mean sleep-duration comparison remained unchanged.

**Top-coded cigarette consumption:** Excluding two responses recorded as 95 or more cigarettes per smoking day reduced the unweighted mean from 11.614 to 11.470 cigarettes.

These analyses assessed the effect of specific data-handling assumptions, not every possible source of bias.

## 6. Research Hypotheses

### Null Hypothesis (H0)

The population mean weekday sleep duration is equal between current smokers and non-current smokers.

H0: μ_current = μ_non-current

### Alternative Hypothesis (H1)

The population mean weekday sleep duration differs between current smokers and non-current smokers.

H1: μ_current ≠ μ_non-current

These hypotheses are two-sided.

**Phase 1 did not test these hypotheses.** The Phase 3 notebook records the test plan before the inferential calculations and identifies the earlier descriptive results.

## 7. Study Limitations

The project has several limitations:

- **Observational design:** The results cannot establish causal relationships or temporal order.
- **Self-reported information:** Sleep duration and smoking behavior may contain reporting errors.
- **Potential confounding:** Age, sex, socioeconomic circumstances, employment patterns, health conditions, and other variables may influence both smoking and sleep.
- **Missing data and exclusions:** Complete-case selection may introduce bias.
- **Sleep-duration coding:** Boundary-coded values do not provide exact durations.
- **Smoking classification:** Combining former and never-established smokers may conceal differences between these groups.
- **Complex survey design:** Phase 1 did not calculate survey-design-adjusted confidence intervals or perform statistical significance tests.

The observed difference in sleep duration should therefore be interpreted as descriptive rather than causal.

## 8. Project Outputs and Next Steps

### Completed Phase 1 Outputs

- [Data exploration notebook](notebooks/01_data_exploration.ipynb)
- [Four descriptive figures](figures/phase1/) and [two summary tables](reports/tables/phase1/)
- [Phase 1 report](reports/phase1/phase1.pdf) and [editable source](reports/phase1/Phase_1.md)
- [Project overview and run instructions](README.md)

### Phase 2 and Phase 3 results

The [probability notebook](notebooks/02_probability.ipynb) and [report](reports/phase2/phase2.pdf) compare raw and weighted short-sleep rates and explore probability models. The within-smoker covariance uses 1,110 complete pairs. The broader 1,159-person intensity sample is used for the bootstrap.

The [inference notebook](notebooks/03_inference.ipynb) and [report](reports/phase3/phase3.pdf) use interview weights and masked strata and PSUs. The weighted mean difference was −10.99 minutes (95% CI −20.50 to −1.49). The exploratory short-sleep gap was +8.68 percentage points (95% CI +3.93 to +13.43). The joint three-category comparison did not reject equality at 0.05. These estimates are unadjusted for potential confounders.

### Potential Next Steps

Later phases may investigate adjusted associations using regression models, age- or sex-specific comparisons and sensitivity to alternative definitions.

The primary Phase 1 findings and detailed methodology are documented in the final Phase 1 report.

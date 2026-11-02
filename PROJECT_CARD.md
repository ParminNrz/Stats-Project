# Project Card

## 1. Project Information

**Project Title:** Cigarette Smoking and Sleep Patterns Among U.S. Adults - Whether smoking status and sleep duration are statistically related

**Project Path:** Path A — NHANES 2021–2023

**Data Source:** National Health and Nutrition Examination Survey (NHANES), conducted by the CDC's National Center for Health Statistics (NCHS).

**Study Period:** August 2021 – August 2023

**Selected Data Files:**
- `DEMO_L.xpt` — Demographic information
- `SMQ_L.xpt` — Smoking questionnaire
- `SLQ_L.xpt` — Sleep questionnaire

**Participant Identifier:** `SEQN`

**Project Status:** Phase 1 — Initial study definition

## 2. Research Questions

### Primary Research Question

Is current cigarette smoking associated with differences in usual sleep duration among U.S. adults aged 20 years and above?

### Secondary Research Questions

1. Among current smokers, is cigarette consumption per smoking day, associated with weekday sleep duration?
2. Do current smokers and nonsmokers differ in their usual sleep and wake times?
3. Does the association between smoking status and sleep duration vary across age groups or between sexes?

### Type of Research Question

The primary research question is **comparative and associational**.

We will compare sleep-duration distributions between current smokers and nonsmokers and investigate whether smoking-related variables are statistically associated with sleep patterns.

Because NHANES is an observational, cross-sectional survey, this study **cannot** establish that cigarette smoking causes changes in sleep duration.

## 3. Study Population and Unit of Observation

### Study Design

This project uses data from NHANES August 2021–August 2023, a cross-sectional, observational health and nutrition survey conducted by the CDC/NCHS.

### Target Population

The target population is the civilian, noninstitutionalized adult population of the United States aged 20 years and older during the survey period.

### Unit of Observation

The unit of observation is an individual NHANES participant.

Each participant is identified using the unique identifier `SEQN`. The demographic, smoking, and sleep datasets will be merged using this identifier, with one row per participant in the resulting participant-level dataset.

### Analytical Sample

The analytical sample will consist of eligible NHANES participants aged 20 years and older who have sufficient smoking information to determine current smoking status and valid weekday sleep-duration data.

The final sample size will be determined after inspecting, merging, and cleaning the datasets.

### Preliminary Inclusion Criteria

- Participants aged 20 years and older.
- Participants eligible for the relevant smoking and sleep questionnaire items.
- Participants whose current smoking status can be determined from the available responses.
- Participants with valid weekday sleep-duration information for the primary analysis.

### Preliminary Exclusion Criteria

- Participants younger than 20 years.
- Participants with missing, refused, unknown, or otherwise unusable smoking information that prevents classification.
- Participants with missing or invalid weekday sleep-duration measurements for the primary analysis.

### Sampling Considerations

NHANES uses a complex, multistage probability sampling design. The analysis will consider the appropriate sampling weights and survey-design variables when estimating characteristics of the target population.

The number of participants excluded at each data-processing step will be recorded and reported in Phase 1.

## 4. Study Variables and Measurement Scales

### 4.1 Primary Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Current cigarette smoking status | Derived from SMQ020 and SMQ040 | Categorical | Nominal | Primary explanatory variable |
| Weekday sleep duration | SLD012 | Quantitative | Ratio | Primary response variable |

The primary analysis will compare usual weekday sleep duration between current cigarette smokers and individuals who do not currently smoke cigarettes.

### 4.2 Smoking Behavior and Intensity

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Lifetime cigarette smoking history | SMQ020 | Categorical | Nominal | Smoking classification |
| Current cigarette smoking frequency | SMQ040 | Categorical | Ordinal | Smoking classification |
| Cigarettes per smoking day | SMD650 | Quantitative (count) | Ratio | Secondary explanatory variable |
| Number of smoking days in the past 30 days | SMD641 | Quantitative (count) | Ratio | Exploratory explanatory variable |
| Menthol versus non-menthol cigarette use | SMD100MN | Categorical | Nominal | Exploratory explanatory variable |

Smoking intensity will be investigated using the number of cigarettes smoked per smoking day. Where questionnaire eligibility and data completeness permit, smoking frequency will also be examined.

The number of smoking days (`SMD641`) is not collected for every adult participant. It will only be analyzed among respondents for whom this question is applicable and available.

Menthol cigarette use will be compared among eligible current smokers. Its relationship with sleep duration will be treated as exploratory.

### 4.3 Household Smoking Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Number of household tobacco smokers | SMD460 | Categorical (0, 1, 2+) | Ordinal | Exploratory explanatory variable |
| Number of people smoking inside the home | SMD470 | Categorical (0, 1, 2+) | Ordinal | Exploratory explanatory variable |

Household smoking data come from the `SMQFAM_L` questionnaire, completed by an adult reference person reporting on tobacco smoking among household members.

These variables describe household smoking conditions rather than a direct measurement of an individual's secondhand-smoke exposure.

The values of 2 or more smokers are grouped into a single category. Therefore, these variables will be treated as ordinal categorical variables rather than exact counts.

Responses to `SMD470` follow a questionnaire skip pattern. For households reporting no smokers in `SMD460`, the corresponding indoor-smoking category may be derived as zero where justified by the questionnaire logic.

Household smoking will be considered a secondary exploratory topic, particularly for comparisons among individuals who do not currently smoke cigarettes.

### 4.4 Sleep Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Weekday sleep duration | SLD012 | Quantitative | Ratio | Primary response variable |
| Weekend sleep duration | SLD013 | Quantitative | Ratio | Secondary response variable |
| Weekday sleep time | SLQ300 | Time of day | Circular time | Secondary outcome |
| Weekday wake time | SLQ310 | Time of day | Circular time | Secondary outcome |
| Weekend sleep time | SLQ320 | Time of day | Circular time | Secondary outcome |
| Weekend wake time | SLQ330 | Time of day | Circular time | Secondary outcome |

Sleep duration is derived from self-reported sleep and wake times and rounded to the nearest half-hour.

Extremely short and long sleep durations are reported as grouped categories (less than 3 hours and 14 hours or more). Their treatment in numerical summaries will be documented.

Sleep and wake times will be handled as clock-time variables because conventional numerical averages can be misleading near midnight.

### 4.5 Demographic Variables

| Variable | NHANES Code | Variable Type | Measurement Scale | Role |
|---|---|---|---|---|
| Age | RIDAGEYR | Quantitative | Ratio | Potential confounding variable |
| Sex | RIAGENDR | Categorical | Nominal | Potential confounding variable |

Age and sex will be used to describe the analytical sample and may be included in later statistical models.

### 4.6 Smoking Status Classification

Smoking status will be derived using `SMQ020` and `SMQ040`.

- **Current smokers:** Smoked at least 100 cigarettes in their lifetime and currently smoke every day or some days.
- **Former smokers:** Smoked at least 100 cigarettes in their lifetime but currently do not smoke.
- **Never-established smokers:** Have not smoked at least 100 cigarettes in their lifetime.

The primary analysis will compare current smokers with non-current smokers. Former and never-established smokers will also be considered separately in secondary or sensitivity analyses.

Participants whose smoking status cannot be reliably classified will not be automatically assigned to the nonsmoking group.

### 4.7 Data Files and Participant Matching

The project will initially use four publicly available NHANES August 2021–August 2023 files:

- `DEMO_L.xpt` — Demographics
- `SMQ_L.xpt` — Cigarette smoking
- `SLQ_L.xpt` — Sleep
- `SMQFAM_L.xpt` — Household smoking

The files will be merged using the unique participant identifier `SEQN`.

The number of participants before and after merging will be documented. The final analytical sample will be restricted to eligible adults aged 20 years and older.

### 4.8 Eligibility, Missing Data, and Analytical Scope

Questionnaire eligibility and skip patterns will be checked before interpreting missing values. Responses such as "Refused" and "Don't know" will be handled separately from valid measurements.

Secondary and exploratory analyses may use different subsets of participants because not every smoking-related question is answered by every respondent.

The primary analysis will not require valid responses to every exploratory variable. This avoids unnecessarily reducing the main analytical sample.

NHANES sampling weights and survey-design variables will be selected according to the data components and population used in each analysis.

The final decision to include exploratory variables in statistical models will depend on data availability, sample size, missingness, and interpretability.

## 5. Preliminary Hypothesis and Anticipated Limitations

### 5.1 Primary Statistical Hypotheses

The primary research question investigates whether current cigarette smoking is associated with differences in usual weekday sleep duration among U.S. adults aged 20 years and older.

The initial statistical hypotheses are:

**Null hypothesis (H0):**

The population mean weekday sleep duration is equal for current smokers and non-current smokers.

H0: μ_smokers = μ_non-smokers

**Alternative hypothesis (H1):**

The population mean weekday sleep duration differs between current smokers and non-current smokers.

H1: μ_smokers ≠ μ_non-smokers

These hypotheses are two-sided because the analysis will allow for differences in either direction.

### 5.2 Preliminary Research Expectation

Current cigarette smokers may report shorter average weekday sleep duration than individuals who do not currently smoke.

We will also explore whether smoking intensity, smoking frequency, menthol cigarette use, and household smoking conditions are associated with differences in sleep duration or sleep schedules.

These are preliminary expectations and research directions, not established findings. Formal hypothesis testing will be conducted in a later phase.

### 5.3 Anticipated Limitations

**1. Observational and Cross-Sectional Design**

NHANES is an observational, cross-sectional survey. The study can identify statistical associations, but it cannot determine whether smoking causes changes in sleep duration. It also does not establish the temporal order of smoking behavior and sleep patterns.

**2. Self-Reported Measurements**

Smoking behavior and sleep schedules are based on participant responses. Recall errors, reporting inaccuracies, and differences in personal interpretation may affect the measurements.

**3. Potential Confounding**

Age, sex, occupation, stress, socioeconomic circumstances, health conditions, and other lifestyle characteristics may be associated with both smoking and sleep duration. Not all potential confounders may be available or fully controlled for in the analysis.

**4. Missing Data and Questionnaire Eligibility**

Some smoking-related questions are only asked of eligible participants. Missing responses may result from questionnaire skip patterns, refusal, nonresponse, or other reasons. Secondary analyses involving smoking intensity, menthol use, or household smoking may therefore include fewer participants than the primary analysis.

**5. Limitations of Sleep Measurements**

Usual sleep duration and reported sleep schedules do not directly measure overall sleep quality. Sleep duration is derived from reported bedtimes and wake times and includes grouped values at the extremes, which may affect statistical summaries.

### 5.4 Interpretation of Results

The analysis will distinguish between observed sample differences and statistical inference about the target population.

Appropriate NHANES survey weights and design variables will be considered when estimating population characteristics and conducting inferential analyses.

Any identified association will be interpreted cautiously, without claiming a causal relationship between smoking and sleep.
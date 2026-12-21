# Cigarette Smoking and Sleep Patterns Among U.S. Adults

**Phase 1 — Descriptive Statistics Report**

**Dataset:** NHANES, August 2021–August 2023  
**Population:** U.S. adults aged 20 years and older  
**Primary variables:** Cigarette smoking status and usual weekday sleep duration

## 1. Introduction
Cigarette smoking and sleep duration are two health-related behaviors that can be examined using population survey data. Understanding how reported sleep patterns differ between smoking groups can help describe associations that may warrant further investigation. However, an observed difference does not necessarily indicate that smoking causes a change in sleep duration.

This project uses publicly available data from the National Health and Nutrition Examination Survey (NHANES), August 2021–August 2023, to investigate the relationship between cigarette smoking status and usual weekday or workday sleep duration among U.S. adults aged 20 years and older.

The primary research question is: **Do current cigarette smokers report different average weekday sleep durations than adults who do not currently smoke?** We compare current smokers with non-current smokers, where the latter category includes former smokers and adults who have not smoked at least 100 cigarettes in their lifetime.

The analysis also examines the distribution and variability of sleep duration within these groups. As a secondary descriptive objective, we summarize cigarette consumption and menthol cigarette use among current smokers.

The same adults answered both questionnaires in one survey cycle. Comparing their group means therefore answers the descriptive question without requiring follow-up over time.

The first phase of the project focuses on data preparation, participant selection, descriptive statistics, visualizations, and comparisons of weighted and unweighted results. Because the data are observational and the measurements are self-reported, the findings are interpreted as descriptive associations rather than evidence of causation.
## 2. Data Sources and Variables
The analysis uses publicly available data from the National Health and Nutrition Examination Survey (NHANES), August 2021–August 2023, conducted by the National Center for Health Statistics (NCHS), part of the U.S. Centers for Disease Control and Prevention (CDC). NHANES collects demographic and health-related information through interviews and examinations.

Five datasets were downloaded and examined during data exploration:

| Dataset | Description | Use in This Study |
|---|---|---|
| `DEMO_L` | Demographic variables and survey weights | Age, demographic characteristics, and survey design |
| `SMQ_L` | Cigarette smoking questionnaire | Smoking status, cigarette consumption, and menthol use |
| `SLQ_L` | Sleep questionnaire | Weekday and weekend sleep measurements |
| `SMQFAM_L` | Household smoking questionnaire | Supplementary household smoking information |
| `SMQRTU_L` | Recent tobacco-use questionnaire | Supplementary recent tobacco-use information |

The primary analytical dataset was constructed by linking the demographics, cigarette smoking, and sleep datasets using `SEQN`, the unique NHANES participant identifier. The household smoking and recent tobacco-use files were examined during data exploration but were not required for the main comparison.

### Smoking Status

Smoking status was derived from two questionnaire variables:

- `SMQ020`: Whether the respondent had smoked at least 100 cigarettes during their lifetime.
- `SMQ040`: Whether the respondent currently smoked cigarettes every day, some days, or not at all.

Participants who reported smoking at least 100 lifetime cigarettes and currently smoking every day or some days were classified as **current smokers**. Those with at least 100 lifetime cigarettes who reported not currently smoking were classified as **former smokers**. Participants reporting fewer than 100 lifetime cigarettes were classified as **never-established smokers**.

For the primary analysis, former smokers and never-established smokers were combined into a **non-current smoker** category. Responses that did not permit classification were treated as unknown.

### Sleep Duration

The primary outcome was `SLD012`, representing usual weekday or workday sleep duration in hours. This variable is derived from reported usual sleep and wake times and is rounded to half-hour increments.

The published value `2` represents less than 3 hours of sleep, while `14` represents 14 hours or more. These categories were excluded from the primary numerical analysis and included in a sensitivity analysis using their published numeric codes as approximations.

### Additional Variables

The two-group and three-category smoking classifications are nominal. Sleep duration is quantitative, recorded in half-hours. Cigarettes per smoking day is a discrete count with grouped endpoints.

The analysis also considered `SMD650`, the reported number of cigarettes smoked per smoking day during the previous 30 days, and `SMD100MN`, an indicator of usual menthol cigarette use.

Demographic variables included age (`RIDAGEYR`), sex (`RIAGENDR`), education (`DMDEDUC2`), and family income-to-poverty ratio (`INDFMPIR`). Survey-design variables included the interview sampling weight (`WTINT2YR`), masked stratum (`SDMVSTRA`), and masked primary sampling unit (`SDMVPSU`).

The primary study population was restricted to adults aged 20 years and older.

The data were loaded from the original SAS transport files using Python and pandas. The original downloaded datasets were preserved without modification.
## 3. Participant Selection and Data Cleaning
The original NHANES August 2021–August 2023 demographic dataset contained 11,933 participants. The study was restricted to adults aged 20 years and older, leaving 7,809 participants.

Demographic, smoking, and sleep questionnaire records were linked using the unique respondent identifier `SEQN`. The identifiers were checked for uniqueness, and no unmatched smoking or sleep records were identified among the age-eligible participants.

Participant exclusions were applied sequentially. First, 29 adults were excluded because their smoking status could not be determined: 7 refused the lifetime smoking question, 7 responded "Don't know," and 15 had no recorded response. This left 7,780 adults with known smoking status.

Next, 96 participants without a recorded usual weekday or workday sleep duration (`SLD012`) were excluded, leaving 7,684 adults.

Finally, the primary analysis excluded 69 participants with boundary-coded sleep durations. Of these, 33 had a recorded value of `2`, representing less than 3 hours, while 36 had a value of `14`, representing 14 hours or more. These were valid questionnaire responses but did not specify exact durations.

The final analytical sample contained **7,615 adults**, comprising 1,131 current smokers, 2,008 former smokers, and 4,476 never-established smokers. Former and never-established smokers were combined into a non-current smoker group containing 6,484 participants.

### Participant-Selection Summary

| Selection stage | Participants remaining | Excluded at stage |
|---|---:|---:|
| Original NHANES sample | 11,933 | — |
| Age 20 years or older | 7,809 | 4,124 |
| Matched to the smoking questionnaire | 7,809 | 0 |
| Matched to the sleep questionnaire | 7,809 | 0 |
| Known smoking status | 7,780 | 29 |
| Available weekday sleep duration | 7,684 | 96 |
| Primary analytical sample | **7,615** | 69 |

All counts in this table are unweighted. The exclusions were applied in sequence to avoid double-counting participants.

### Data Cleaning Decisions

All three core files had unique, nonmissing identifiers. No adult had an unexpected smoking follow-up pattern. All recorded sleep values were either published boundary codes or half-hour values between 3 and 13.5. An unexpected value would trigger a check against the original record and codebook before any exclusion or recoding.

Responses coded as refused or "Don't know" were not treated as valid smoking-status categories. Questionnaire skip patterns were distinguished from actual nonresponse, so structurally missing answers to follow-up questions were not automatically treated as data-quality errors.

The original NHANES files were preserved without modification. Cleaned variables were created separately for the analysis.

For the secondary smoking-intensity analysis, responses coded `999` ("Don't know") in `SMD650` were excluded from numerical calculations. Two valid responses top-coded at 95 or more cigarettes were retained at their published value of 95, with this approximation documented.

The primary sleep analysis excluded boundary-coded observations, while a sensitivity analysis included them using the published codes of 2 and 14 as numerical approximations. This allowed us to assess whether the exclusion decision materially changed the descriptive comparison.

Participants were not excluded from the primary analysis solely because optional demographic variables, such as family income-to-poverty ratio, were missing.
## 4. Sampling Design and Survey Weights
NHANES uses a stratified, multistage, clustered probability sampling design to collect information about the civilian, noninstitutionalized U.S. population. Participants are selected through multiple sampling stages rather than through simple random sampling.

In this design, strata organize the sampling process, while primary sampling units (PSUs) represent clusters selected at an early sampling stage. Individuals within the same PSU may have correlated characteristics, which must be considered when estimating statistical uncertainty.

The final analytical sample contained 7,615 adults. All participants had nonmissing, positive interview sampling weights (`WTINT2YR`) and valid masked sampling-design identifiers (`SDMVSTRA` and `SDMVPSU`). The sample contained 15 distinct masked strata and 30 distinct stratum–PSU combinations, with two represented PSUs in each stratum.

### Selection of Survey Weights

The main variables used in this study, including cigarette smoking status and usual weekday sleep duration, were collected through interview questionnaires. Therefore, the two-year interview sampling weight (`WTINT2YR`) was used for weighted descriptive estimates.

The NHANES interview weights incorporate adjustments related to unequal selection probabilities, survey nonresponse, and population calibration. Applying these weights helps account for differences between the sample composition and the population represented by the survey.

Both unweighted and interview-weighted descriptive statistics were calculated. For example, the unweighted mean sleep duration among current smokers was 7.56 hours, compared with an interview-weighted mean of 7.53 hours. Among non-current smokers, the corresponding means were 7.74 and 7.72 hours.

Current smokers represented 14.85% of the unweighted analytical sample and 14.36% when interview weights were applied. These differences illustrate the effect of weighting on the descriptive results.

### Interpretation of Weighted Estimates

The weighted means and percentages were calculated using interview weights, but survey-design-adjusted standard errors and confidence intervals were not estimated in this phase.

Proper uncertainty estimation would additionally account for the survey's stratification and clustering through `SDMVSTRA` and `SDMVPSU`.

Furthermore, the original NHANES weights do not automatically correct for exclusions introduced by this study's complete-case selection rules. Consequently, the weighted statistics should be interpreted as descriptive estimates from the retained analytical sample rather than definitive national estimates.

No hypothesis tests or causal conclusions are presented in this phase.
## 5. Descriptive Statistics
### 5.1 Smoking Status Distribution

The final analytical sample consisted of 7,615 adults aged 20 years and older. Of these, 4,476 (58.78%) were classified as never-established smokers, 2,008 (26.37%) as former smokers, and 1,131 (14.85%) as current smokers.

For the primary sleep-duration comparison, former and never-established smokers were combined into a non-current smoking group of 6,484 participants.

**Table 1. Smoking-status distribution in the analytical sample**

| Smoking status | Participants | Unweighted percentage |
|---|---:|---:|
| Never-established | 4,476 | 58.78% |
| Former | 2,008 | 26.37% |
| Current | 1,131 | 14.85% |
| **Total** | **7,615** | **100.00%** |

When the interview sampling weights were applied to the two-group comparison, current smokers represented 14.36% of the weighted analytical sample, compared with 14.85% in the unweighted sample. Non-current smokers represented 85.64% and 85.15%, respectively.

These percentages describe the retained analytical sample. The weighted percentages should not be interpreted as definitive national smoking-prevalence estimates because the original survey weights do not automatically correct for the study's additional exclusions.

### 5.2 Weekday Sleep Duration by Smoking Status

Current smokers reported slightly shorter usual weekday or workday sleep durations than non-current smokers.

**Table 2. Descriptive statistics for weekday sleep duration (hours)**

| Statistic | Current smokers | Non-current smokers |
|---|---:|---:|
| Participants | 1,131 | 6,484 |
| Unweighted mean | 7.56 | 7.74 |
| Interview-weighted mean | 7.53 | 7.72 |
| Median | 7.50 | 8.00 |
| Standard deviation | 1.72 | 1.47 |
| First quartile (Q1) | 6.50 | 7.00 |
| Third quartile (Q3) | 8.50 | 8.50 |
| Interquartile range (IQR) | 2.00 | 1.50 |

The mean answers the average-hours question directly. Calculating 60 times the unrounded difference (current minus non-current) gave −11.10 minutes unweighted and −10.99 minutes with interview weights.

The standard deviation measures spread in hours. The median is less sensitive to extreme values. Q1 and Q3 bound the middle half, and their difference measures spread with less influence from the tails. These summaries help describe rounded sleep times when the most extreme responses are only available as ranges.

The median weekday sleep duration was 7.5 hours among current smokers and 8.0 hours among non-current smokers.

Current smokers also showed greater variability in sleep duration, with a standard deviation of 1.72 hours and an IQR of 2.0 hours, compared with 1.47 hours and 1.5 hours among non-current smokers.

The quartiles indicate that the middle 50% of current smokers reported between 6.5 and 8.5 hours of weekday sleep, whereas the middle 50% of non-current smokers reported between 7.0 and 8.5 hours.

These results describe an association within the analytical sample. No statistical significance or causal relationship is established.

### 5.3 Cigarette Consumption Among Current Smokers

Among 1,183 adults classified as current smokers before the sleep-data restrictions, 1,159 provided usable responses to the cigarette-consumption question (`SMD650`).

**Table 3. Cigarettes smoked per smoking day among current smokers**

| Statistic | Value |
|---|---:|
| Valid responses | 1,159 |
| Unweighted mean | 11.61 |
| Median | 10.00 |
| Standard deviation | 10.01 |
| First quartile (Q1) | 5.00 |
| Third quartile (Q3) | 20.00 |
| Interquartile range (IQR) | 15.00 |
| Minimum recorded value | 1 |
| Maximum recorded value | 95 (top-coded) |

The upper tail pulls the mean above the median. The median and IQR help describe typical consumption when a few high counts strongly influence the mean. Code 1 includes one or fewer cigarettes and code 95 includes 95 or more.

Among respondents with valid cigarette counts, 293 (25.28%) reported smoking at least 20 cigarettes per smoking day, while 69 (5.95%) reported at least 30. The latter group contributed 19.93% of the sum of recorded cigarette counts, showing that relatively high consumption values have a disproportionate influence on the arithmetic mean.

Nine responses coded as 999 ("Don't know") and 15 missing responses were excluded from these calculations. Two valid observations were top-coded at 95 or more cigarettes. Excluding those two observations reduced the mean from 11.614 to 11.470 cigarettes per smoking day.

These figures describe cigarette consumption on days when respondents smoked, not necessarily average consumption across all calendar days.

### 5.4 Menthol Cigarette Use

Among the 1,183 current smokers, 1,165 had usable menthol-use responses (`SMD100MN`).

Of these, 709 (60.86%) reported non-menthol cigarettes, and 456 (39.14%) reported menthol cigarettes. Eighteen responses were unavailable or coded as unknown.

These percentages are unweighted and describe current smokers with valid responses, before applying the sleep-data restrictions. They should not be interpreted as nationally representative estimates.
## 6. Visualizations
The following four visualizations summarize the distribution of smoking status and weekday sleep duration in the final analytical sample of 7,615 adults. All figures are based on unweighted observations.

### 6.1 Weekday Sleep Duration by Smoking Status — Boxplot

![Boxplot comparing weekday sleep duration between current and non-current smokers](../../figures/phase1/sleep_duration_boxplot.png)

**Figure 1.** Boxplot of usual weekday or workday sleep duration by smoking status (unweighted; n = 7,615). The center line of each box represents the median, the box covers the interquartile range, and points beyond the whiskers indicate potential outliers under the standard 1.5 × IQR rule.

Current smokers have a lower median sleep duration (7.5 hours) than non-current smokers (8.0 hours). Their larger interquartile range (2.0 versus 1.5 hours) also indicates greater variation within the middle half of the distribution.

### 6.2 Distribution of Weekday Sleep Duration — Histogram

![Histogram of usual weekday sleep duration](../../figures/phase1/sleep_duration_histogram.png)

**Figure 2.** Histogram of usual weekday or workday sleep duration among adults in the final analytical sample (unweighted; n = 7,615). Bars represent participant counts at reported sleep durations.

Sleep duration is concentrated around 7–9 hours, with the largest number of participants reporting approximately 8 hours. Relatively few participants report very short or very long sleep durations. The half-hour intervals correspond to the precision of the published sleep-duration variable.

### 6.3 Smoking-Status Distribution — Bar Chart

![Bar chart showing participant counts for smoking-status categories](../../figures/phase1/smoking_status_frequency.png)

**Figure 3.** Distribution of smoking-status categories in the final analytical sample (unweighted; n = 7,615).

Never-established smokers form the largest group (4,476 participants; 58.78%), followed by former smokers (2,008; 26.37%) and current smokers (1,131; 14.85%). These proportions describe the analytical sample and should not be interpreted as nationally representative smoking-prevalence estimates.

### 6.4 Sleep Duration Distributions by Smoking Status — Density Plot

![Density curves comparing weekday sleep duration between current and non-current smokers](../../figures/phase1/sleep_duration_density_by_smoking.png)

**Figure 4.** Kernel density estimates of weekday or workday sleep duration for current and non-current smokers (unweighted; n = 7,615). Each group is normalized separately to allow comparison of distribution shapes despite unequal sample sizes.

Both groups have their highest estimated density near 8 hours. The distribution among current smokers appears broader and less concentrated around its peak, consistent with its larger standard deviation (1.72 versus 1.47 hours).

The curves overlap substantially, indicating that reported sleep durations are not clearly separated by smoking status. Because sleep duration is recorded in half-hour increments, the smoothed density curves should be interpreted as approximations rather than exact frequency distributions.

## 7. Sensitivity Analyses
Two sensitivity analyses were performed to assess how selected data-handling decisions affected the descriptive results.

### 7.1 Inclusion of Boundary-Coded Sleep Durations

The primary analysis excluded 69 participants whose weekday sleep durations were recorded in boundary categories: 33 with less than 3 hours and 36 with 14 hours or more.

A sensitivity analysis retained these participants, using the published values of 2 and 14 hours as numerical approximations. This increased the analytical sample from 7,615 to 7,684 adults.

**Table 4. Sleep-duration sensitivity analysis (unweighted means, hours)**

| Smoking group | Primary N | Primary mean | Sensitivity N | Sensitivity mean |
|---|---:|---:|---:|---:|
| Current smokers | 1,131 | 7.56 | 1,152 | 7.53 |
| Non-current smokers | 6,484 | 7.74 | 6,532 | 7.75 |

The unweighted mean difference (current minus non-current) changed from −11.10 to −13.46 minutes when we included the boundary categories.

The corresponding interview-weighted means were 7.526 hours for current smokers and 7.733 for non-current smokers. Using the full precision of both means, the gap changed from −10.99 to −12.41 minutes.

These results were similar to the primary weighted means of 7.53 and 7.72 hours, respectively. Therefore, including the boundary-coded observations did not change the direction of the observed association.

However, using the published boundary codes as exact numerical values is an approximation. The true durations represented by these categories are not known.

### 7.2 Effect of Top-Coded Cigarette Consumption

Two current smokers had valid cigarette-consumption responses top-coded at 95 or more cigarettes per smoking day.

When these observations were included using the recorded value of 95, the unweighted mean cigarette consumption was 11.614 cigarettes per smoking day. Excluding the two observations reduced the mean to 11.470, a difference of 0.144 cigarettes.

This suggests that the two top-coded observations had a relatively small influence on the overall mean. Nevertheless, other high-consumption values also contribute to the distribution's upper tail.

Among the 1,159 current smokers with valid cigarette-count responses, 69 (5.95%) reported at least 30 cigarettes per smoking day. These observations accounted for 19.93% of the sum of recorded cigarette counts.

Valid high-consumption observations were retained in the main descriptive analysis rather than removed solely because they were unusually large.

### 7.3 Summary

The sensitivity analyses showed that the direction of the sleep-duration comparison remained unchanged when boundary-coded observations were included. The cigarette-consumption mean was also relatively insensitive to excluding the two top-coded responses.

These findings support the stability of the reported descriptive results under the specific alternative assumptions examined. They do not establish statistical significance or eliminate the possibility of bias from other sources.
## 8. Study Limitations
The findings of this study should be interpreted in light of several methodological limitations.

First, NHANES provides observational data. The differences in reported sleep duration between current and non-current smokers do not establish that cigarette smoking causes changes in sleep duration. Other factors, including age, sex, health conditions, employment schedules, and socioeconomic characteristics, may influence both smoking behavior and sleep patterns. The descriptive comparisons in this phase do not adjust for these potential confounders.

Second, cigarette smoking and sleep duration were measured through self-reported questionnaire responses. These measures may be affected by recall errors, reporting inaccuracies, or differences between usual and actual behavior. The sleep variable describes usual weekday or workday duration rather than objectively measured sleep.

Third, the primary analysis excluded 194 adults after the age restriction because of unknown smoking status, unavailable sleep duration, or boundary-coded sleep responses. If excluded participants differ systematically from included participants, these exclusions could introduce selection bias.

Fourth, the sleep-duration variable includes values representing intervals rather than exact durations. Specifically, the published codes of 2 and 14 correspond to less than 3 hours and 14 hours or more. Our primary analysis excluded these observations, while a sensitivity analysis retained them using approximate numerical values. The similarity of the results under these two approaches does not eliminate other sources of measurement uncertainty.

Fifth, former smokers and never-established smokers were combined into one non-current smoker category for the primary comparison. Although this provides a simple comparison, these groups may differ in smoking history, health characteristics, and sleep patterns. Their combination could conceal meaningful differences.

Finally, NHANES uses a complex sampling design involving weights, strata, and clusters. Although interview weights were applied to selected descriptive estimates, survey-design-adjusted standard errors and confidence intervals were not calculated in this phase. The survey weights also do not automatically correct for exclusions introduced by our analytical sample restrictions. Therefore, weighted estimates should be interpreted cautiously.

Overall, this analysis identifies descriptive differences in reported sleep duration across smoking groups but does not establish statistical significance or causation.
## 9. Conclusion
The Phase 1 analysis examined the relationship between cigarette smoking status and usual weekday or workday sleep duration among U.S. adults aged 20 years and older using NHANES August 2021–August 2023 data.

The final analytical sample contained 7,615 adults, including 1,131 current smokers and 6,484 non-current smokers. Current smokers reported an unweighted mean sleep duration of 7.56 hours, compared with 7.74 hours among non-current smokers. The corresponding interview-weighted means were 7.53 and 7.72 hours.

These results indicate a relatively small descriptive difference in average sleep duration, with current smokers reporting approximately 11 minutes less weekday sleep. Current smokers also showed greater variability, as reflected in their higher standard deviation and interquartile range.

A sensitivity analysis that included 69 boundary-coded sleep-duration observations produced a similar comparison, suggesting that the observed pattern was not strongly dependent on this exclusion decision.

The analysis also summarized cigarette consumption among current smokers. Among respondents with usable cigarette-count data, the unweighted mean was 11.61 cigarettes per smoking day, and the median was 10. Higher consumption values contributed disproportionately to the arithmetic mean.

Overall, the findings suggest an association between current cigarette smoking and slightly shorter reported weekday sleep duration in the analytical sample. However, the analysis is descriptive and does not establish statistical significance or causation.

Subsequent phases of the project can investigate this relationship using formal statistical inference and regression methods, including adjustment for potential confounding variables and appropriate treatment of the NHANES complex sampling design.

## References
1. National Center for Health Statistics (NCHS). (2024). *NHANES August 2021–August 2023: Demographic Variables and Sample Weights (DEMO_L).* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm

2. National Center for Health Statistics (NCHS). (2024). *NHANES August 2021–August 2023: Smoking — Cigarette Use (SMQ_L).* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm

3. National Center for Health Statistics (NCHS). (2024). *NHANES August 2021–August 2023: Sleep Disorders (SLQ_L).* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm

4. National Center for Health Statistics (NCHS). (2024). *NHANES August 2021–August 2023: Smoking — Household Smokers (SMQFAM_L).* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQFAM_L.htm

5. National Center for Health Statistics (NCHS). (2024). *NHANES August 2021–August 2023: Smoking — Recent Tobacco Use (SMQRTU_L).* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQRTU_L.htm

6. National Center for Health Statistics (NCHS). (2024). *Brief Overview of Sample Design, Nonresponse Bias Assessment, and Analytic Guidelines for NHANES August 2021–August 2023.* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023

7. National Center for Health Statistics (NCHS). *NHANES Tutorials: Weighting Module.* Centers for Disease Control and Prevention.  
   https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx

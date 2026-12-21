# Smoking and short weekday sleep

**Phase 2 | Probability and distributions | NHANES August 2021 to August 2023**

Do current smokers report different average weekday sleep from non-current smokers? The Phase 1 interview-weighted gap was −10.99 minutes. Here we also ask how often sleep falls below seven hours. **The unweighted share was 28.29% among current smokers and 19.77% among non-current smokers.**

## One adult, two events

Start with 11,933 respondents. All 7,809 aged 20 or older matched both questionnaires by SEQN. Excluding 29 unknown smoking statuses, 96 missing sleep measurements and 69 grouped sleep endpoints in sequence left 7,615 people. Select one of them uniformly at random for the unweighted calculations.

- **C** means at least 100 lifetime cigarettes and now smoking daily or some days. **N** combines former and never-established smokers.
- **X** means usual weekday or workday sleep (SLD012) in hours. The main sample spans 3 to 13.5 hours in half-hour steps. **S** means X < 7. Exactly seven hours falls in the “At least 7 hours” column.

Seven hours is the lower end of CDC's daily adult guidance. Weekday reports do not capture all sleep over 24 hours or diagnose a sleep disorder. X remains the primary outcome.

**Table 1. Unweighted adults by smoking group and usual weekday sleep.**

| Smoking group | Under 7 hours | At least 7 hours | Total |
|---|---:|---:|---:|
| Current | 320 | 811 | 1,131 |
| Non-current | 1,282 | 5,202 | 6,484 |
| Total | 1,602 | 6,013 | 7,615 |

Dividing the margins by 7,615 gives P(C) = 1,131/7,615 = 14.85% and P(S) = 1,602/7,615 = 21.04%. Both events apply to 320/7,615 = 4.20% of the sample.

## Which denominator answers the question?

![Short sleep in each smoking group](../../figures/phase2/conditional_sleep.png)

**Figure 1.** Unweighted percentages of retained adults aged 20 or older. Dividing by each row total gives P(S given C) = 320/1,131 and P(S given N) = 1,282/6,484. The gap is +8.52 percentage points, current minus non-current.

### Independence

If C and S were independent, each row would have the same 21.04% short-sleep rate. Instead, the rates differ from the overall percentage by +7.26 and −1.27 points. The observed joint share of 4.20% exceeds P(C) × P(S) = 3.12% by 1.08 points. This departure describes the table. Sampling variation can also produce differences.

Weighting the two row rates by their sample shares recovers the overall rate. The two components are 320/7,615 and 1,282/7,615, which add to 1,602/7,615.

### Bayes' rule

Among short sleepers, how common was current smoking? P(C given S) = P(S given C) × P(C) / P(S). Substituting the unrounded fractions gives (320/1,131) × (1,131/7,615) / (1,602/7,615) = 320/1,602 = **19.98%**. The direct count agrees. This is higher than 14.85% overall. The reverse probability of 28.29% conditions on the 1,131 current smokers.

## What changes with interview weights?

For each group, sum WTINT2YR over people with the event and divide by its sum over everyone in that group. All main weights were positive and finite. Interview weights keep the 1,673 interview-only participants eligible. The survey weights adjust for unequal selection and nonresponse. They may leave bias from our exclusions.

**Table 2. Raw counts and rates versus interview-weighted rates, main sample. Change is weighted minus raw in percentage points.**

| Event and group | Count | Adults | Raw | Weighted | Change |
|---|---:|---:|---:|---:|---:|
| Under 7, all | 1,602 | 7,615 | 21.04% | 20.81% | −0.23 |
| Under 7, current | 320 | 1,131 | 28.29% | 28.24% | −0.05 |
| Under 7, non-current | 1,282 | 6,484 | 19.77% | 19.56% | −0.21 |
| Current smoking, all | 1,131 | 7,615 | 14.85% | 14.36% | −0.49 |

The weighted short-sleep gap was +8.68 percentage points. The smoking share also reproduces Phase 1.

### Sensitivity to grouped responses

Among 7,684 adults with known smoking status and recorded sleep, the 33 responses below three hours count as short and the 36 at fourteen hours or more do not. This use of ranges needs no assumptions about exact hours. The resulting raw proportions were 334/1,152 and 1,301/6,532, a gap of +9.08 points. The weighted rates were 28.74% and 19.63%, a gap of +9.11 points. The direction held under both rules.

## Counts in groups of 25

Let K count short sleepers in 25 people. With a fixed group size, binary outcomes, independent trials and a common probability p = 1,602/7,615, the binomial model assigns each count k probability C(25,k) × p^k × (1 − p)^(25 − k).

Sort by SEQN and shuffle once with NumPy seed 2026. The first 7,600 adults form 304 disjoint groups. Only this exercise sets aside the last 15. Groups of 25 give several expected events per group and hundreds of groups to compare.

![Observed and fitted event counts](../../figures/phase2/binomial_comparison.png)

**Figure 2.** Unweighted groups of 25 retained adults. Each diamond is 304 times the binomial probability. The observed mean of 5.257 almost matches 25p = 5.259. The empirical variance was 4.309 versus 25p(1 − p) = 4.153. Ten groups had at least ten short sleepers, compared with 7.39 expected.

One group sampled without replacement has a hypergeometric count. With just 25 of 7,615 adults in a group, the binomial is a useful approximation. The groups share one finite pool, p comes from that pool and shuffling cannot undo survey clustering. The agreement at the center is therefore a limited model check.

## How closely do hours follow a normal curve?

![Half-hour histograms](../../figures/phase2/sleep_histograms.png)

**Figure 3.** Unweighted percentages within each sample, in bins centered on the recorded half-hours. Eight hours is the most common report. Current smokers have a lower peak and greater spread.

**Table 3. Empirical moments of X. The mean is sum(X)/n and variance is the mean squared deviation using divisor n. SD is its square root.**

| Group | Adults | Mean (h) | Variance (h²) | SD (h) |
|---|---:|---:|---:|---:|
| All | 7,615 | 7.714 | 2.287 | 1.512 |
| Current | 1,131 | 7.557 | 2.971 | 1.724 |
| Non-current | 6,484 | 7.742 | 2.163 | 1.471 |

The means differ by −11.10 minutes before weighting. Reported hours vary considerably more within each group than the gap between means. Phase 1 used n − 1 for the sample variance.

![Normal quantile comparison](../../figures/phase2/sleep_qq.png)

**Figure 4.** Unweighted quantiles of 7,615 reports against normal quantiles at (rank − 0.5)/n. The line uses the empirical mean and SD. Half-hour ties produce steps. The distribution is mildly left-skewed (skewness −0.10). The center roughly follows the line, but the low tail flattens at three hours and the upper tail departs near 12 to 13 hours. A normal curve extends beyond the retained range and can misstate extreme probabilities.

## Cigarettes per smoking day and sleep

For the secondary question, let Y be recorded cigarettes per smoking day (SMD650). Of the 1,131 current smokers in the sleep comparison, 1,110 have valid counts. The larger Phase 1 intensity sample of 1,159 did not require eligible sleep. Missing, refused and unknown counts are excluded. The endpoints mean one or fewer and 95 or more. No values are assigned to nonsmokers.

![Cigarette counts and hours of sleep](../../figures/phase2/sleep_intensity.png)

**Figure 5.** Each point is one unweighted complete pair. Darker areas indicate overlapping observations. Many adults reported 10 or 20 cigarettes and their sleep times vary widely even at the same count.

Averaging (X − mean X) × (Y − mean Y) over the 1,110 pairs gives **−0.605 hours times cigarettes per smoking day**. The direction is negative. Removing the one top-coded pair in an exploratory check gives −0.565. The measure depends on units and could miss curvature.

### Interpretation and sources

Current smokers more often reported fewer than seven hours, even though the two distributions overlap substantially. Self-report, missingness and differences in age, employment or health could influence both comparisons. These cross-sectional data cannot establish causation.

CDC/NCHS, NHANES August 2021 to August 2023. [Demographics and weights](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm), [smoking](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm), [sleep](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm) and [CDC adult sleep guidance](https://www.cdc.gov/sleep/about/index.html). Calculations and full-precision tables come from `02_probability.ipynb`.

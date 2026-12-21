# Weekday sleep by smoking status

**Phase 3 | Estimation and inference | NHANES August 2021 to August 2023**

**Current smokers reported 10.99 fewer minutes of weekday sleep on average.** The 95% confidence interval (CI) runs from 1.49 to 20.50 fewer minutes. The estimate describes a difference between groups in a cross-sectional survey. It cannot establish that smoking caused the difference.

## Study question and population

Do current and non-current smokers aged 20 or older report different mean weekday or workday sleep? The intended population is civilian, noninstitutionalized U.S. adults in that age range. The estimates apply to the subgroup with classifiable smoking and usable sleep. Generalization to excluded adults requires additional assumptions.

Starting with 11,933 respondents, both questionnaires matched all 7,809 age-eligible adults by SEQN. Sequential exclusions removed 29 with unknown smoking, 96 missing sleep and 69 with sleep recorded only as a boundary range. The main 7,615 adults reported 3 to 13.5 hours in half-hour steps.

Current smokers reported at least 100 lifetime cigarettes and now smoked daily or some days. Non-current smokers include former and never-established smokers. The groups contain different people who may share survey clusters.

### Decisions before testing

The project card specified the two-sided mean comparison. Phase 1 means were known. The secondary under-seven event was added after Phase 1. Its descriptive rates were also known before testing. Both comparisons subtract non-current from current.

- For mean hours, test a zero difference against a nonzero difference. For the proportion reporting fewer than seven hours, test the same hypotheses on the difference in shares. Exactly seven hours counts outside this event.
- Use two-sided design t tests with α = 0.05 and 95% CIs. The primary mean test stands alone. The short-sleep and joint three-category tests are exploratory at nominal 0.05. Neither supports a family-wide claim.
- For the three-category comparison, test equal means against at least one difference. Preselect two contrasts against never-established smokers, with Bonferroni intervals for the pair.

## Sampling variability in a classroom experiment

Treat each of the 7,615 observed sleep times as equally likely. With NumPy seed 1405, draw 2,000 independent samples with replacement at each size, first 50 and then 200. Save one mean per sample. The individual empirical mean is 7.714 hours and the empirical standard deviation (SD) is 1.512 hours.

![Simulated distributions of sleep means](../../figures/phase3/sampling_distribution.png)

**Figure 1.** Each histogram counts 2,000 unweighted sample means on the same hourly scale. The vertical line marks the original empirical mean. Larger samples produce a narrower distribution.

**Table 1. Independent sampling from the empirical distribution. Standard errors (SEs) are in hours.**

| Sample size | Mean of means | SD across means | Individual SD / √n |
|---|---:|---:|---:|
| 50 | 7.7205 | 0.2145 | 0.2139 |
| 200 | 7.7139 | 0.1087 | 0.1069 |

Quadrupling sample size approximately halves the SE. Individual SD describes differences between people, while the SE describes how much the statistic varies across samples. These simulated draws ignore the survey design, so their SEs apply only to this experiment.

## How survey uncertainty was estimated

We retained all 11,933 interviews when defining the design. Each WTINT2YR weight was positive and finite. Nesting SDMVPSU within SDMVSTRA gave 30 masked primary sampling units (PSUs) in 15 strata. All domains used for inference contained every PSU, giving 30 − 15 = 15 design degrees of freedom.

Within a domain the estimator is the sum of weight times outcome divided by the domain weight total. A short-sleep indicator of 1 or 0 makes this a proportion. The weighted current-smoking share of 14.36% reproduces Phase 1.

### Taylor linearization

For a mean, each eligible adult contributes weight times deviation from the weighted mean, divided by total domain weight. Others contribute zero. Sum within each PSU. With two PSUs per stratum, summing the squared within-stratum differences gives the approximate variance under first-stage sampling with replacement. Its square root is the design SE.

**Table 2. Interview-weighted estimates with 95% t intervals, 15 df. The raw counts refer to adults. Percentage SEs are in percentage points.**

| Outcome | Group | Adults | Estimate | SE | 95% CI |
|---|---|---:|---:|---:|---:|
| Hours | All | 7,615 | 7.691 | 0.020 | 7.649 to 7.733 |
| Hours | Current | 1,131 | 7.534 | 0.065 | 7.395 to 7.673 |
| Hours | Non-current | 6,484 | 7.717 | 0.023 | 7.668 to 7.767 |
| Under 7 (%) | All | 7,615 | 20.81 | 0.45 | 19.85 to 21.76 |
| Under 7 (%) | Current | 1,131 | 28.24 | 1.90 | 24.19 to 32.30 |
| Under 7 (%) | Non-current | 6,484 | 19.56 | 0.56 | 18.37 to 20.75 |

Current smokers have wider intervals for both outcomes. This group is smaller and shows greater individual spread in hours. In repeated samples under these assumptions, about 95% of intervals formed using the estimate plus or minus 2.131 times its SE would cover the fixed target. The CI describes precision of an estimate, not the range of individual sleep times.

## Two direct comparisons

![Weekday sleep by smoking group](../../figures/phase3/sleep_by_group.png)

**Figure 2.** Unweighted half-hour bins show substantial overlap and differing spreads. The 1.5 IQR rule flagged 23 current and 358 non-current smokers. These observations were within the eligible range and remained in the analysis.

The current group included 320 short sleepers and 811 others, versus 1,282 and 5,202 in the comparison group. The smallest approximate effective size for the proportion was 560, using p(1 − p) divided by estimated variance. Both outcomes had support in each group. The symmetric proportion intervals are approximations, and all endpoints were between 0% and 100%.

The two group estimators can move together across PSUs. Subtract their linearized contributions before estimating variance. This includes the covariance term in Var(C) + Var(N) − 2 Cov(C,N). Multiplying by 60 converts hours to minutes. Multiplying proportions by 100 gives percentage points.

**Table 3. Weighted differences, current minus non-current. Each t statistic divides the estimate by its SE. Both tests have 15 df.**

| Outcome | Difference | SE | 95% CI | t | Two-sided p |
|---|---:|---:|---:|---:|---:|
| Minutes | −10.99 | 4.46 | −20.50 to −1.49 | −2.465 | 0.0263 |
| Short sleep (points) | +8.68 | 2.23 | +3.93 to +13.43 | 3.894 | 0.00144 |

Both CIs exclude zero. At the stated levels, both tests reject their respective nulls. If each null and the design assumptions held, the chance of an absolute t at least as large as observed would be about 2.63% for hours and 0.14% for short sleep.

## How stable is the cigarette-count estimate?

The separate intensity sample starts with 1,183 adult current smokers before sleep exclusions. Of these, 1,159 have a usable SMD650 count. The lower endpoint represents one or fewer and the upper endpoint 95 or more. The raw mean of 11.61 exceeds the median of 10. A long right tail motivates comparing interval methods for the weighted mean.

![Weighted means from resampled PSUs](../../figures/phase3/bootstrap_intensity.png)

**Figure 3.** Weighted mean recorded cigarettes per smoking day across 5,000 bootstrap replicates, seed 2027. The solid line marks the original estimate. Dashed lines mark the 2.5th and 97.5th percentiles.

For each Rao-Wu rescaled bootstrap replicate, draw one of the two PSUs at random in each stratum and double all selected weights. This is the m − 1 draw rule for m = 2 PSUs. All members of a cluster stay together. Recompute the same weighted domain mean. All replicates had positive denominators and finite estimates.

**Table 4. Same weighted mean and 1,159 respondents in both methods. Units are cigarettes per smoking day.**

| Method | Estimate | SE | 95% CI | Width |
|---|---:|---:|---:|---:|
| Taylor t | 11.530 | 0.453 | 10.565 to 12.496 | 1.930 |
| Bootstrap percentile | 11.530 | 0.452 | 10.647 to 12.373 | 1.726 |

The percentile interval extends about 0.88 below the estimate and 0.84 above. Despite the right tail in individual counts, the distribution of means is nearly symmetric. The percentile interval is narrower, with a similar SE. This comparison uses masked first-stage clusters and fixed final weights. It cannot recreate all original calibration steps.

## Three-group comparison (one-way ANOVA equivalent)

**Does average weekday sleep differ by smoking status?** The primary test pooled former and never-established smokers. Here the factor has three levels. Each of the 7,615 eligible adults belongs to exactly one group.

**Null hypothesis.** The three population means are equal. **Alternative.** At least one mean differs. We use a 5% significance level for this exploratory analysis.

**Table 5.** Group sizes and sample SDs are unweighted. Mean sleep, design SE and 95% confidence limits use interview weights. All sleep measures are in hours.

| Smoking group | Adults | SD | Mean | SE | 95% CI |
|---|---:|---:|---:|---:|---:|
| Current | 1,131 | 1.724 | 7.534 | 0.065 | 7.395 to 7.673 |
| Former | 2,008 | 1.516 | 7.749 | 0.046 | 7.650 to 7.848 |
| Never-established | 4,476 | 1.450 | 7.705 | 0.019 | 7.665 to 7.745 |

### Assumptions and diagnostics

![Boxplots and normal residual plot](../../figures/phase3/three_group_checks.png)

**Figure 4.** Unweighted boxplots and a normal Q-Q plot of individual sleep times minus each group's weighted mean. Half-hour rounding produces steps. The tails depart from the straight line.

The 1.5 IQR rule flagged 23 current, 17 former and 233 never-established smokers. The groups have different quartiles and spreads, so their cutoffs differ. All flagged values met the sleep eligibility rule and remained in the analysis.

Ordinary one-way ANOVA assumes independent errors with a common variance. Sample SDs differ, and adults in the same PSU may have related outcomes. A survey Wald F test uses the estimated covariance of group differences, allowing unequal spreads and accounting for shared clusters.

## Overall test and planned comparisons

**Survey Wald F test.** The two contrasts compare current and former smokers separately with never-established smokers. Under the null both differences are zero. Taylor linearization estimates their covariance. Dividing the joint Wald statistic by two gives the F statistic. All groups cover the same 30 PSUs across 15 strata, giving 15 design degrees of freedom.

**Table 6.** Overall test of equal mean weekday sleep. The numerator uses two contrasts. The denominator uses the design degrees of freedom.

| Factor | Wald W | Test df | Design df | F | p-value |
|---|---:|---:|---:|---:|---:|
| Smoking status | 6.104 | 2 | 15 | 3.052 | 0.0772 |

**Decision.** Under equal means and the survey assumptions, the probability of an F statistic at least this large is about 7.7% using the approximate F(2, 15) reference. At 5%, evidence is insufficient to reject equal means. This leaves uncertainty about whether any means differ. The overall test alone cannot identify a specific pair.

![Weighted means and planned contrasts](../../figures/phase3/three_group_comparison.png)

**Figure 5.** Weighted mean sleep with 95% intervals (left) and differences from never-established smokers with Bonferroni intervals (right). The dashed line marks zero difference.

**Table 7.** Planned differences from never-established smokers in minutes per weekday. The two 97.5% intervals give approximately 95% simultaneous coverage with the Bonferroni adjustment.

| Smoking group | Difference | SE | 97.5% CI |
|---|---:|---:|---:|
| Current | -10.26 | 4.16 | -20.62 to +0.10 |
| Former | +2.65 | 2.36 | -3.23 to +8.52 |

Both intervals include zero. The primary two-group result addresses one pooled difference. The exploratory three-group test evaluates two restrictions together, so its decision can differ.

## What the estimates mean

The average gap was modest relative to individual SDs of roughly 1.5 to 1.7 hours. It was also smaller than a 30-minute recording step. A group average can still differ by less than that step. The primary interval allows differences ranging from about one and a half to twenty and a half minutes.

The secondary contrast amounts to about nine additional short sleepers per 100 current smokers compared with 100 non-current smokers. A difference at a threshold can coexist with a small shift in average hours when the distributions have different spreads.

### Limits of interpretation

These are self-reported cross-sectional observations. Age, employment, health and other factors may influence both smoking and sleep. Weighting adjusts the original survey representation, but the exclusions could still bias estimates. The 15 design degrees of freedom limit precision. The working models cannot establish cause, time order or clinical importance.

### Sources and reproducibility

The analysis uses public CDC/NCHS [demographics](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm), [smoking](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm) and [sleep](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm) interview data. The calculations in `03_inference.ipynb` use the following references.

- CDC/NCHS, [NHANES variance estimation](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx). Full design, domain estimation and degrees of freedom.
- SAS/STAT, [SURVEYMEANS statistical computations](https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_surveymeans_details06.htm). Taylor variance for a weighted mean.
- Statistics Canada, [Variance estimation, chapter 7](https://www150.statcan.gc.ca/n1/pub/71-526-x/2017001/chapt7-eng.htm). Rescaled bootstrap weights, equation 7.1.
- Lumley, [Survey Wald tests](https://r-survey.r-forge.r-project.org/pkgdown/docs/reference/regTermTest.html). Design-based joint testing with an F reference.

**Method note for course review.** This implementation uses the documented survey methods above in place of a course-specific template. The resampling and three-group choices have not been verified against TA code.

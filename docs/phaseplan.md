Cigarette smoking and weekday sleep among U.S. adults
NHANES August 2021–August 2023 · Track A · Statistics project, Fall 1405

Do current cigarette smokers aged 20 or older report different mean weekday or workday sleep duration from adults who do not currently smoke? The comparison group combines former and never-established smokers. The data are observational and self-reported.

Phase 1 verdict — the main analysis reproduces, but the submission checklist is still open. The 7,615-person sample, both CSV tables and four figures checked out. The repository needs a clean saved notebook, a data guide, the requested PDF path and a Git tag. A few sentences in the report would make the statistical reasoning explicit. GitHub alone cannot verify the CW upload or topic registration.

Phase 1 audit · Fixes in order · Setup · Phase 2 · Phase 3 · Submission · Coding rules · Data guide
Start here
1. Check the submitted version. Compare the reviewed commit with the copy on your computer and the CW receipt. Keep the submitted copy intact. This review covers the GitHub version at a918987 on branch phase-1, checked on 20 December 2026.
2. Check the course channel. All three dates below have passed as of the review. The brief says deadlines are firm. Check the latest TA notice and the record of what CW received. If something was omitted, ask how to record a correction. Keep actual dates and preserve prior submissions.
3. Work in order. Resolve the Phase 1 items below, rebuild the analysis data once, then carry the same definitions into both phases. Obtain the course's NHANES survey template early. The descriptive steps can proceed while you locate it.
Phase	Course window in 1405	Deadline in 2026	Base points	Explicit report path	Git tag
1 · Description	18 Mehr – 12 Aban	3 November	12.5	reports/phase1.pdf	phase-1
2 · Probability	12–27 Aban	18 November	15.5	reports/phase2.pdf	phase-2
3 · Inference	28 Aban – 27 Azar	18 December	22	reports/phase3.pdf	phase-3
The requirements come from the teaching team's From Statistical Foundations to Reproducible Research (amarpr.pdf), pp. 4–13 and 18–21. Page numbers marked report below refer to your own Phase 1 PDF. The proposed seven-hour cutoff, simulation sizes, confidence level, filenames for intermediate outputs and order of work are planning choices. The rubric allows other defensible choices. Keep your registered question and coordinate material changes with the TAs.
Phase 1 audit
What was reproduced
I ran the notebook from a fresh kernel with all five public CDC files, the pinned dependencies and Python 3.12.14. All 40 code cells completed. Both files under reports/tables/ matched the saved CSVs. The four regenerated charts showed the same data with small rendering differences. I also recalculated the main counts and means separately from the CDC files.
Measure	Current	Non-current
Adults in the main comparison	1,131	6,484
Unweighted mean sleep in hours	7.55659	7.74152
Interview-weighted mean sleep in hours	7.53399	7.71718
Median in hours	7.50	8.00
Sample standard deviation (SD) in hours	1.72	1.47
Interquartile range (IQR) in hours	2.00	1.50
Current smokers reported approximately 11 fewer minutes of weekday sleep on average after weighting. This descriptive difference does not establish a causal effect. Use current minus non-current throughout the following plan so that shorter sleep among current smokers has a negative sign.
Project card and ten shared tasks
The project card covers the nine items on brief pp. 5–6. Sections 1–3 give the track, files, neutral title, question, unit, population and question type. Section 4 gives scales and roles. Sections 6–7 give the initial two-sided hypothesis and more than two limitations.
Brief section 5 task	Finding	Evidence and action
1. Source and collection	Met	Report pp. 2–4 and 18 identify the cycle, public CDC files and interview measurements.
2. Observation unit	Met	Report pp. 3–5 and notebook cells 4, 9 and 12 establish one participant per SEQN with one-to-one joins.
3. Sampling and generalization	Met	Report pp. 7 and 16 describe probability sampling, nonresponse, clustering and limits on generalization.
4. Measurement scales	Met in card	Card section 4 classifies the variables. For clarity in the PDF, identify the binary and three-category nominal groups, quantitative hours rounded to half-hours and the discrete cigarette count.
5. Quality audit	Covered, make checks visible	Report pp. 5–6 and notebook cells 4, 8, 15, 40 and 46 cover duplicates, skips, special codes, range and missingness. Summarize the zero-error checks below in the report.
6. Frequencies and distributions	Met	Report pp. 8–10 give smoking counts, percentages, sleep and intensity summaries with interpretation.
7. Center and spread	Strengthen rationale	Report pp. 9–11 present the requested statistics. Explain why each measure is informative for these distributions.
8. At least four meaningful charts	Met	Report pp. 11–13 show a boxplot, half-hour histogram, smoking bar chart and two density curves on one chart, with captions and interpretation.
9. Descriptive comparison	Met	Report pp. 8–9 and 17 compare two groups without significance or causal claims.
10. Final question and suitability	Question clear, rationale implicit	Report pp. 2 and 17 agree. Add one sentence explaining how the same adults provide both measurements and why a cross-sectional difference answers the descriptive question.
All four NHANES tasks
Brief p. 7	Finding from the report and rerun
A1. Files, key and counts	Met. DEMO_L, SMQ_L and SLQ_L link on SEQN. All 7,809 age-eligible adults matched in each questionnaire. Report pp. 3–5 and notebook cells 12, 19–20.
A2. Weights and design	Met. Report p. 7 explains unequal representation and WTINT2YR. All 7,615 have positive interview weights, with 15 masked strata and 30 distinct stratum–PSU pairs.
A3. Raw and weighted summaries	Met. Report pp. 7–9 compare mean hours and the current-smoking share, 14.85% unweighted versus 14.36% weighted.
A4. Eligibility and exclusions	Met. Report pp. 5–6 show 11,933 → 7,809 → 7,780 → 7,684 → 7,615. The last three losses are 29 unknown smoking statuses, 96 missing sleep values and 69 boundary records, counted sequentially.
Phase 1 fixes
Work on a copy or a new working branch. The checked repository has nine incremental commits, an updated root README, the project card, requirements, figures and tables. Keep those files. These steps address the items still open.
1. Save a clean notebook. Open notebooks/data_exploration.ipynb from notebooks/. Choose Restart Kernel and Run All Cells, then save. The committed copy shows a KeyError at cell 21 (saved as In[42]), followed by 23 code cells with no execution number. I reproduced that error by running the demographics merge twice. pandas then creates _x and _y versions of seven columns. For a permanent fix, keep the filtered table from cell 16 as an unchanged base and rebuild main_sample from it on every merge. Attach RIDSTATR with the other demographic columns once, then remove the second merge in cell 24 if you consolidate them. Verify one WTINT2YR column, 7,615 unique IDs and no tracebacks. Cell numbers here count Markdown cells too.
2. Make the data guide visible. Copy the supplied data guide to data/README.md. In .gitignore replace the line data/ with the two lines below. Keep the existing *.xpt rule. Check git status --short --untracked-files=all -- data/. Only the guide should appear before staging.
   /data/*
   !/data/README.md
3. Tighten the report. On p. 5 explicitly show 7,809 → 7,809 after each adult match. The check found no duplicate IDs in the three core files, no unexpected adult smoking follow-up combinations and no out-of-range or off-grid main sleep times. Explain the checks and what you would do with an invalid record. On pp. 9–11 explain that the mean directly answers the average-hours question and SD measures dispersion in hours. The median resists extreme values. Q1 and Q3 delimit the middle half, and their difference measures spread with less sensitivity to the tails. Connect these choices to rounding, boundary codes and the long upper tail of SMD650.
4. Use full precision. On report pp. 9 and 14 calculate each gap as 60 × (current mean − non-current mean) before rounding. Main differences are −11.10 minutes unweighted and −10.99 weighted. The report's 10.8 and 11.4 minute magnitudes use rounded means. With boundary codes retained as approximations, the gaps are −13.46 and −12.41 minutes. Keep the same sign convention in the PDF, card and future reports.
5. Use the explicit file path. The PDF exists at reports/phase1/Phase_1.pdf. The brief suggests subfolders on p. 19 and explicitly requests reports/phase1.pdf on p. 8. Keep the editable source in its existing folder. Export the final PDF to the explicit path, verify all four figures and update any links. If keeping both copies, ensure they match.
6. Check the tag separately. GitHub showed refs/heads/phase-1 and no refs/tags/phase-1. A branch can advance. A tag identifies a particular submission. Use the submission steps only after confirming which original or corrected commit the course expects. Avoid moving a tag or presenting a later correction as an earlier submission.
7. Verify external evidence. Check the central topic registration, the CW ZIP and its timestamp against the TA instructions. None of these can be established from the GitHub files. Record any correction request and reply separately.
Shared setup
1. Rebuild the inputs
Use your existing environment if it already works. For a fresh install with Python 3.12 available, open PowerShell in your project folder. The first command checks that you are in the folder containing the dependency file.
Get-Item .\requirements.txt
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Select .venv as the notebook kernel. Follow the rebuild guide and check the counts before copying any procedure forward. The current notebook loads all five XPT files. For the main question, only the three core files are needed.
2. Keep the cohorts separate
Use	Starting records	Final check
Main hours, events and group comparisons	main_sample or comparison_data after all primary restrictions	7,615
Binary sleep sensitivity check	sensitivity_sample with known smoking and recorded sleep	7,684
Cigarette count versus sleep	Current smokers in main_sample with valid SMD650	1,110
Standalone cigarette intensity summary	Adult current smokers before sleep exclusions with valid SMD650	1,159
Survey design for inference	All interviewed respondents with valid interview weights, before age and analysis flags	11,933 demographics rows before any weight validation
1. Keep the original three-category smoking_status alongside the two-category smoking_group. Mark missing or unclassifiable responses explicitly before combining categories. A simple “everything else is non-current” rule would misclassify unknowns in the full file.
2. Make a short, shared preparation step that starts from demographics, left-joins smoking and sleep by SEQN and creates named inclusion flags. Compare the selected IDs to the original notebook's sample. Keep the full table for Phase 3. Avoid requiring a previous notebook to remain open in memory.
3. Create notebooks/phase2_probability.ipynb and notebooks/phase3_inference.ipynb. Have each run the same preparation logic from a fresh kernel. Put phase outputs in separate reports/tables/phase2/, reports/tables/phase3/, figures/phase2/ and figures/phase3/ folders. These names are suggestions.
4. Above each analysis cell write the question, unit, sample, weight choice and expected output. Below it record the observed result, its interpretation and one limitation. Save inputs and exclusions as counts, never as lists of participant identifiers in the report.
5. Use the coding rules. Keep the existing Python stack and the TA template for survey methods. Record the version and purpose of any extra tool. Make separate commits when data preparation, tables, figures and each report are actually ready.
Phase 2
Goal — turn the smoking and sleep question into probabilities and check which simple distributions describe the data. Cover the nine shared tasks on brief pp. 8–9 and the four Track A tasks on p. 9. Finish with reports/phase2.pdf, probability code, final tables and figures, and the phase-2 tag. No hypothesis tests, formal correlation inference or bootstrap are needed here.
Brief pp. 8–9	Work through	Evidence to keep
Shared 1–4, 9 and A1	2.1–2.4	Definitions, two-way table, subgroup rates, independence and Bayes checks
A4	2.5	Raw and weighted versions of the same proportion
Shared 5 and A2	2.6	Observed counts in equal groups compared with the binomial
Shared 6–7 and A3	2.7	Histogram, Q–Q plot, expectation and variance
Shared 8	2.8	Complete-pair scatterplot, covariance and direction
2.1 Define the events before counting
1. Start the notebook with the 7,615 eligible people. Confirm one row per SEQN, no missing primary fields and the expected 1,131 versus 6,484 split.
2. Describe the experiment as selecting one retained adult uniformly at random for the unweighted calculations. The unit is a person. Keep the population-weighted version separate.
3. Define C as current smoking and N as non-current smoking. Define X as SLD012 in hours and S as X < 7. A value of exactly 7 belongs in the comparison category. Create a 0/1 indicator for S after establishing that X is available.
4. Explain the threshold. Seven hours is the lower end of CDC adult sleep recommendations. Here it defines a secondary event based on reported weekday or workday sleep. It cannot diagnose a disorder or measure all sleep over 24 hours. Keep X numeric for the main mean comparison.
5. Save definitions.csv with one row per event or variable. Include source columns, rule, units, valid codes, treatment of missing values and eligible sample. Check a 6.5-hour record, a 7-hour record and a missing record by hand.
2.2 Build one count table and check every denominator
Use pd.crosstab on smoking group and the indicator. Set the order explicitly. Replace each letter below with the count produced by the notebook. Use this same table for Steps 2.3–2.5.
Smoking group	S, under 7 hours	At least 7 hours	Total
Current (C)	a	b	1,131
Non-current (N)	c	d	6,484
Total	a + c	b + d	7,615
1. Check that a+b=1131, c+d=6484 and the four interior counts sum to 7,615. If totals differ, check the exact threshold, optional missing fields and whether 2 or 14 slipped into the main sample.
2. Save the raw version as event_counts.csv. Divide all four interior counts by 7,615 for joint_probabilities.csv. Add the row and column margins. The four interior probabilities must sum to 1 before rounding.
3. Report both marginal probabilities, P(C)=1131/7615 and P(S)=(a+c)/7615, and the joint probability P(C ∩ S)=a/7615. Interpret each in a sentence using the actual event names. The joint probability cannot exceed either marginal.
4. As a cross-check, P(C) should reproduce the Phase 1 unweighted 14.85% to two decimal places. Compute with full precision and round only when displaying.
2.3 Compare the two subgroups and assess independence
1. Divide by row totals to find P(S given C)=a/1131 and P(S given N)=c/6484. Include each numerator and denominator in conditional_sleep.csv. Verify that the two percentages within each row total 100%.
2. Express the contrast as 100 × [P(S given C) − P(S given N)] percentage points. Describe which group has the larger observed proportion, or how close the proportions are. Reserve statistical significance for Phase 3.
3. Make one bar chart with a zero baseline, group names, percentages and unweighted group sizes. Use an axis labeled “Adults reporting under 7 hours (%)”. Put the sample rule in the caption.
4. Calculate the joint probability expected under independence, P(S) × P(C). Put it beside a/7615 and subtract expected from observed. Also compare both conditional rates with the overall rate. Explain what would be equal under independence and how far the data depart from that pattern.
5. Check P(S)=P(S given C)P(C)+P(S given N)P(N). If this fails, inspect the denominators. A small empirical discrepancy from independence can occur by chance. Keep this discussion descriptive.
2.4 Reverse the question with Bayes' rule
1. Ask how knowing that an adult reports under seven hours changes the probability that they are a current smoker. Begin with P(C).
2. Multiply P(S given C) by P(C) and divide by P(S) to obtain P(C given S). Use the unrounded numbers from the same unweighted table.
3. Independently count the fraction of short sleepers who are current smokers, a/(a+c). Confirm agreement with Bayes' rule. If the denominator is zero, the conditional probability is undefined.
4. Compare the updated probability with 1131/7615. Explain why a/(a+c) and a/1131 answer different questions. Neither describes a causal effect. This setup supplies a natural Bayes exercise. A replacement exercise would require TA approval.
2.5 Compare raw and weighted probabilities
1. Keep the same people and event. Confirm WTINT2YR is finite and positive on all 7,615 rows. The adult smoking and sleep questionnaires are interview components. An examination weight would wrongly lose the interview-only participants.
2. Compute the unweighted short-sleep rate by averaging the indicator. Compute its weighted counterpart as sum(weight × indicator) / sum(weight). With NumPy, np.average(indicator, weights=weights) should agree.
3. Repeat within each smoking group, restricting both the numerator and the denominator to that group. Include an overall current-smoking row as a check against the Phase 1 weighted 14.36%.
4. Save weighted_probabilities.csv with group, raw n, event count, raw %, weighted % and weighted minus raw in percentage points. Keep participant counts unweighted. Explain unequal selection, nonresponse adjustments and the remaining risk of bias from analytic exclusions.
5. Recommended sensitivity check. Repeat the binary comparison on the 7,684 with known smoking and recorded sleep. Code 2 means under 3 hours and definitely qualifies. Code 14 means at least 14 and definitely does not. This use of their ranges avoids assigning exact durations. Check that the added 69 records contribute exactly 33 events and 36 non-events overall. Label this table separately.
2.6 Compare observed counts with a binomial model
The Track A requirement is to compare event counts in equal-sized subsamples with the binomial model. Use actual participants for the observed side of the comparison.
1. Define K as the number reporting under seven hours in a group of 25 adults. Set p=(a+c)/7615 from the unweighted pool. Record the proposed reference model K ~ Binomial(25,p). The block size of 25 is a practical choice.
2. Sort the main sample by SEQN, then shuffle the 7,615 row positions once with a recorded seed, for example np.random.default_rng(2026). Use the first 7,600 shuffled positions as 304 non-overlapping groups of 25. Set the other 15 aside for this exercise only. Keep all 7,615 for the original rate and other analyses.
3. Sum the indicator in each group. Confirm 304 integer counts from 0 to 25 and that their sum equals the event count among the 7,600 used rows. Tabulate the frequency for every possible k, including zero-frequency outcomes.
4. For each k, calculate math.comb(25, k) * p**k * (1-p)**(25-k). Multiply by 304 for the expected number of groups. Check that the probabilities total 1 and expected frequencies total 304 up to floating-point rounding. Save k, observed frequency and expected frequency as binomial_comparison.csv.
5. Plot observed bars with the expected counts overlaid as points. Label the horizontal axis “Number under 7 hours out of 25” and vertical axis “Number of groups”. Compare the observed mean and variance of K with 25p and 25p(1−p). Describe differences at the center and tails.
6. Explain fixed group size, binary outcomes, a common success probability and independent trials. Sampling without replacement from a finite pool gives a hypergeometric count for one random block. The small block fraction makes the binomial a useful approximation. Blocks from one partition are dependent, the fitted p comes from the same records, and shuffling cannot undo the survey design. Treat this as a model check within the retained sample.
2.7 Assess the normal approximation and calculate moments
1. Start with unweighted X in the main sample. Plot a half-hour histogram centered at 3, 3.5, …, 13.5 using edges 2.75, 3.25, …, 13.75. Check that the bars account for all 7,615 people. Inspect the same distribution within each smoking group on comparable axes.
2. Draw a normal Q–Q plot. Sort the observed hours. For ranks i from 1 to n, use (i−0.5)/n as the plotting probability. The standard library's statistics.NormalDist().inv_cdf gives the theoretical normal quantile. Plot observed hours against quantiles with a reference line using the observed mean and SD.
3. Describe the center, skew, tail departures, unusual values and the steps caused by half-hour rounding. Discuss the restricted range and the excluded boundary categories. Say where a normal approximation looks useful and where it would distort tail probabilities. A normality test by itself does not cover this task.
4. Compute the empirical expectation sum(X)/n. Compute empirical variance as sum((X−mean)**2)/n using ddof=0. Show the SD as its square root. If you also use sample variance with ddof=1, label it separately to explain any small difference from Phase 1.
5. Repeat for current and non-current smokers in sleep_moments.csv. Give n, mean in hours, variance in hours squared and SD in hours. Check the means and sample SDs against the audit. Explain the practical meaning of greater dispersion even when the average differs little.
2.8 Examine two quantitative variables
1. Use the project card's secondary smoking-intensity question. Start with the 1,131 current smokers in the main sleep sample. Keep valid SMD650 from 1 to 95. Remove missing, refused (777) and unknown (999) responses from this calculation. Expect 1,110 complete pairs. The earlier 1,159 include people without an eligible sleep measurement.
2. Use X for sleep hours and Y for cigarettes per smoking day. Record that code 1 includes one or fewer and 95 includes 95 or more. Retain the published endpoints with a note. Never assign nonsmokers zero for this within-smoker analysis.
3. Plot cigarettes per smoking day horizontally and weekday sleep hours vertically. Use small transparent points to expose overlaps. If you spread tied points slightly for display, keep the actual recorded values for calculation.
4. Compute empirical covariance as sum((X−mean_X) × (Y−mean_Y))/n on the same pairs. Check it with np.cov(X,Y,ddof=0)[0,1]. If the class uses sample covariance, change both denominators to n−1 and say so.
5. Report units of hours times cigarettes per smoking day, sign, visible pattern and any influence from extreme counts. A covariance near zero can coexist with a curved pattern. Avoid interpreting its magnitude as a standardized measure or making a causal claim. Save the plot, pair count and covariance.
2.9 Assemble and check the Phase 2 report
- [ ] Open with the research question, 7,615-person inclusion rule, the event definitions and the separate role of the weights.
- [ ] Present the counts, marginals, joint probability, two subgroup probabilities, independence comparison and Bayes calculation together. Show the numerator and denominator at least once for each type.
- [ ] Include the weighted comparison, observed versus binomial plot, histogram and Q–Q plot, moment table, scatterplot and covariance. Give each output a caption with units, sample and weighting.
- [ ] Explain one pattern and one limitation for each model. Keep the form of the data distinct from assumptions about a sampling distribution.
- [ ] Export reports/phase2.pdf. Rebuild tables and figures from a fresh kernel. Confirm that the PDF uses the final numbers and follow the submission checklist.
Phase 3
Goal — estimate uncertainty around the original mean comparison and a related proportion comparison. Cover the nine shared tasks and three NHANES tasks on brief pp. 11–12. Page 13 specifies reports/phase3.pdf, inference code, a table of tests and confidence intervals, and the phase-3 tag.
Brief pp. 11–12	Work through	Evidence to keep
Shared 1–2	3.1–3.3	Parameters, estimators, survey design and sampling distribution
Shared 3 and A1	3.4	Weighted point estimate, design SE and CI
Shared 4–6, 9 and A2	3.5	Two hypotheses, assumptions, effects, CIs, p-values and interpretation
Shared 7	3.6	Comparable bootstrap and standard intervals
Shared 8 and A3	3.7	Three-group comparison, assumptions and limits of the omnibus result
3.1 Write the analysis decisions before running tests
1. Keep the primary two-sided question from PROJECT_CARD.md section 6. You have already seen the Phase 1 means. Say so and keep the original direction and comparison. Label the under-seven-hours analysis as a secondary question proposed after Phase 1.
2. Define the target as the civilian, noninstitutionalized U.S. adult population aged 20 or older during the cycle. Explain that your main estimates use the eligible, observed-response subgroup with non-boundary sleep values. Generalizing to all adults would require assumptions about exclusions and measurement error.
3. Choose and record the confidence level and significance level. A conventional plan is 95% confidence intervals (CIs) and two-sided α = 0.05. Keep the mean comparison primary. Report all planned analyses and state how you handle multiple secondary comparisons. Avoid selecting tests after viewing p-values.
4. Save the table below as a plan in the notebook before calculating the results. For every row, state the group order and the weight and design method. Choose how you will discuss practical importance in minutes and percentage points, with a reason for any threshold.
Target quantity	Sample estimator	Units
μ, mean weekday sleep in the eligible adult population	Sum of w × X divided by sum of w in the domain	Hours
p, proportion with weekday sleep under 7 hours	Sum of w × S divided by sum of w in the domain, S coded 0 or 1	Proportion
Δμ = μC − μN	Current weighted mean minus non-current weighted mean	Hours, also minutes
Δp = pC − pN	Current weighted proportion minus non-current weighted proportion	Proportion, also percentage points
Here w is WTINT2YR. C and N refer to the current and non-current domains. The means and proportions describe different features of the sleep distribution. One measures average duration and the other measures how often a threshold is crossed.
3.2 Build the NHANES survey design once
1. Return to the full interview file from shared setup. Keep one row per respondent and preserve records outside the analytic subgroup. Verify positive interview weights and nonmissing design identifiers. Investigate unexpected missing or zero values against the codebook before proceeding.
2. Use the TA's NHANES template. Identify the weight as WTINT2YR, stratum as SDMVSTRA and primary sampling unit (PSU) as SDMVPSU nested in stratum. PSU codes 1 and 2 repeat across strata. The retained sample contains 30 stratum–PSU pairs.
3. Define the full survey design first. Use its domain or subpopulation feature for age, known smoking, usable sleep and the primary range. For example, an adult with unknown status must remain outside both smoking groups. Keep them available to the design procedure as appropriate. Subsetting a raw table to the 7,615 people before building the design can give incorrect variance estimates.
4. Reproduce the Phase 1 weighted group means and shares using the design. Compare against a direct weighted average on the identical rows. Check 1,131 current, 6,484 non-current and the same 15 strata and 30 pairs. Investigate discrepancies before estimating uncertainty.
5. For population CIs and tests, use the taught survey variance method, such as Taylor linearization. Record its name, design degrees of freedom and any warnings. A weighted average alone supplies a point estimate. Using a sum of weights as the number of people or plugging it into an ordinary t test gives misleading precision.
6. If class code only computes point estimates, get the teaching team's template mentioned on p. 11 before making population claims. Ask how it handles subgroup contrasts, a three-level test and survey bootstrap replicates. The CDC variance tutorial explains why the full survey design matters.
3.3 Demonstrate sampling variability and standard error
Use a simple classroom experiment to show how a statistic changes between samples. Keep this experiment distinct from the NHANES variance calculation.
1. Choose the unweighted mean of X as the statistic. Treat the observed 7,615 sleep values as an empirical distribution for this exercise. Compute the full empirical mean and SD first.
2. Use a fixed generator, for example np.random.default_rng(1405). Set a sample size of 50 and repeat 2,000 times. Each time draw 50 values with replacement, compute one sample mean and append just that mean to a list. A small loop is sufficient.
3. Repeat with samples of 200 using the same generator stream. Check that each list contains exactly 2,000 finite means. The average of each list should be near the empirical mean. Investigate a large discrepancy in the center.
4. Compute the sample SD of each list of means using ddof=1. This estimates the standard error (SE) under the simulated sampling mechanism. Compare it with the empirical SD of individual values divided by the square root of the simulated sample size. Going from 50 to 200 should roughly halve this SE.
5. Plot both distributions on the same horizontal scale with a line at the original empirical mean. Save a table of simulated n, number of repetitions, mean of means, empirical SE and reference SE. Explain the distinction between variation across people and variation across sample means.
6. Label the figure “Independent draws from the observed sleep distribution”. This experiment illustrates the concept. Use the separate survey SE in the main results.
3.4 Estimate a single parameter and its interval
1. Start with μ for the eligible adult domain. Record raw n, unit, weighted mean, survey SE, design degrees of freedom, confidence level and CI limits. This supplies both the shared single-parameter task and Track A's weighted interval.
2. When the course template uses a symmetric t interval, check estimate ± t* × design SE with its reported degrees of freedom. If the template uses another interval method, state the method. Verify that the result matches the software to the displayed precision.
3. Repeat for each smoking group. Add the weighted proportion under seven hours per group with the course's survey proportion interval. Express proportions and both endpoints consistently as percentages. Check that limits are plausible and flag sparse or unstable domains.
4. Explain the confidence level in terms of repeated samples. Under the sampling design and method assumptions, about 95% of intervals produced this way would cover the fixed target mean. Your particular interval describes uncertainty in that mean. It does not contain 95% of people's sleep times or assign a 95% probability to the fixed mean.
5. Save estimates_ci.csv. Compare group CI widths in the light of actual design SEs, variability and group sizes. Overlap between two separate intervals cannot replace a direct interval for the difference.
3.5 Run two distinct tests and estimate both effects
The smoking groups contain different people, so these are unpaired comparisons. Respondents within a survey cluster can still be correlated. Use the joint survey design for both groups. A weekday-versus-weekend analysis of the same people would instead require pairing.
Decision	Test 1 · primary	Test 2 · secondary
Response	X in hours	S, the 0/1 indicator for X under 7
Null	μC − μN = 0	pC − pN = 0
Alternative	μC − μN ≠ 0	pC − pN ≠ 0
Procedure	Survey-adjusted contrast of two means	Survey-adjusted contrast of two proportions, equivalently two indicator means
Effect and CI	Difference in hours, then × 60 for minutes	Difference in proportions, then × 100 for percentage points
1. Before testing, confirm that the groups are mutually exclusive, each response has a valid scale and both groups are represented across the design. Inspect the group histograms and outliers. Check the actual counts below and at or above seven hours in each group, the number of supporting PSUs, effective information and any small-domain warnings. Record how missingness or selection could affect inference.
2. Estimate both group means together, then request the current-minus-non-current contrast. Repeat using the binary outcome. If the template supplies a covariance matrix, verify Var(C−N)=Var(C)+Var(N)−2Cov(C,N) for the two estimates. Obtain the SE by taking the square root. Do not subtract CI endpoints or assume the covariance is zero.
3. Calculate a CI for each contrast and use the matching two-sided design-adjusted test. For a t contrast with null difference zero, check t = estimated difference / design SE, the design degrees of freedom and the two-sided tail area. If the template reports a different statistic, label it accurately and use that reference distribution.
4. Convert the effect, SE and both CI endpoints to minutes or percentage points together. The primary weighted point estimate should be near −10.99 minutes if you have preserved the Phase 1 sample and direction. The p-values and interval widths must come from the design calculation.
5. Record the test statistic, degrees of freedom, p-value, α and decision for each outcome. If p < α, reject that null under the stated assumptions. Otherwise state that the data provide insufficient evidence to reject it. A failure to reject does not prove equal sleep or equal proportions.
6. Interpret each p-value in context. Assuming its null and the method assumptions, it is the probability of a test statistic at least as extreme as the observed one in either direction. Avoid interpreting it as the probability that the null is true. When the test and CI use the same two-sided method and level, check that the decision agrees with whether zero is excluded.
7. Discuss magnitude even if the p-value is small. Compare the minute difference and its interval with individual variability and the half-hour measurement grid. A group average can differ by less than an individual recording increment. Discuss whether plausible differences matter in practice and avoid claims that smoking caused the difference.
3.6 Construct a bootstrap interval for a skewed quantity
Use the mean recorded cigarettes per smoking day among eligible current smokers with a valid SMD650 response. This is a secondary quantity already motivated by report pp. 9–10 and 14. Its long right tail and top coding give a concrete reason to compare interval methods.
1. Start from the adult current-smoker domain before sleep restrictions. Of 1,183 adults, 1,159 have a usable recorded count. Keep the published 1 and 95 endpoints and note the coding limits. The unweighted mean of about 11.61 and median of 10 are checks for this domain. A weighted mean may differ.
2. Choose the same parameter, sample, weight convention and confidence level for both intervals. For the survey version calculate the weighted mean and its standard design-based interval first. For the second interval use the course's stratified PSU bootstrap procedure or bootstrap replicate weights supplied by the teaching team. Check the method name. Jackknife and balanced repeated replication are different procedures and do not satisfy the bootstrap task.
3. Record the seed and number of replicates, for example 5,000 if the method generates them. With supplied bootstrap weights, use the prescribed replicate count, scaling and interval rule. Keep each sampled cluster together within its stratum and apply the template's weight adjustments. Avoid resampling individual rows independently for a national CI.
4. In each replicate recompute the mean on the same eligible domain. Check that the total weight is positive, the estimate is finite and units remain cigarettes per smoking day. Count and investigate invalid replicates. Never silently replace them with zero.
5. Plot the replicate estimates and mark the original estimate. For a method that supports a percentile interval, use the 2.5th and 97.5th percentiles for 95% coverage. Some survey replicate methods instead use a scaled replicate variance to form the CI. Follow the specific template and identify the method in the table.
6. If the class teaches only a simple row bootstrap, use it as an explicitly unweighted classroom exercise on the same 1,159 observed counts. Draw 1,159 with replacement per repetition, save the mean and take the two percentiles. Compare with the ordinary unweighted t interval on those same counts. Explain the independent-draw assumption and check with the TA whether this fulfills the bootstrap task. Keep the required survey-weighted inference in Steps 3.4–3.5 separate.
7. Export bootstrap_comparison.csv with quantity, domain, method, resampling unit, n, estimate, lower and upper limits and width. Compare asymmetry and width. A skewed outcome can still yield a fairly symmetric distribution of its mean. Report the observed behavior even if both methods agree.
3.7 Compare all three smoking categories
1. Retrieve smoking_status from the main sample. Check 1,131 current, 2,008 former and 4,476 never-established. Use this mutually exclusive factor. Including a fourth non-current level would count people twice.
2. Ask whether mean X is equal across these three groups. Write the null μcurrent = μformer = μnever-established and the alternative that at least one mean differs. Keep the predeclared level. The project already has a meaningful three-group structure.
3. Show each group's n, weighted mean and CI plus descriptive SD, boxplot and a residual Q–Q plot. For the residual check, subtract each person's group mean from their observed hours. Check outliers, approximate shape, within-group spread and the sampling dependence. Record any assumption problems and the method chosen in response.
4. Use the course's survey-aware one-way ANOVA or taught equivalent, such as a joint design-adjusted test of the two independent group contrasts. Record the omnibus statistic, relevant degrees of freedom and p-value. Ordinary one-way ANOVA assumes independent errors and common variance. An ordinary ANOVA or Welch test alone would still ignore survey clustering.
5. Report group estimates and effect contrasts with CIs beside the omnibus result. The combined test can indicate a difference somewhere among the groups. It cannot identify which pairs differ. If specific follow-ups are justified, list them and the taught multiplicity adjustment before testing. Distinguish exploratory pairwise results from the original two-group question.
6. If a valid three-group comparison genuinely cannot be carried out, document why and obtain teaching-team approval for a comparable inferential activity, as described on brief p. 11.
3.8 Assemble and check the Phase 3 report
- [ ] Start with the target population, sample flow, definitions, hypotheses and α. Describe the strata, nested PSUs, interview weight, domains and variance method.
- [ ] Include the sampling-distribution figure and explain SD versus SE. Keep the classroom simulation and the actual survey analysis clearly labeled.
- [ ] Include a weighted single-parameter CI, a direct two-group difference CI, two planned tests, the bootstrap versus standard interval and the three-group comparison.
- [ ] Build tests_and_ci.csv with one row per planned contrast and an omnibus row. Use columns for outcome, groups and raw n, method, estimate, unit, SE, CI limits, null, statistic, degrees of freedom, p-value, α and decision. Mark inapplicable omnibus fields with a dash and link to the group estimates and contrasts.
- [ ] Write the primary answer in minutes and the secondary answer in percentage points with CIs. Explain practical importance, possible confounding, self-report, rounding, selection and the limits of cross-sectional evidence. Save regression and formal correlation for Phase 4.
- [ ] Export reports/phase3.pdf. Rebuild all outputs, inspect the PDF and complete the submission checks below.
Submission
Check the work before tagging it
1. Rerun from a clean session. Use the exact environment and the files listed in the data guide. Restart the kernel, run cells in order and check for errors, stale cells and warnings. Confirm tables and figures were genuinely regenerated. Save the notebook. Reopen it and check the last output.
2. Trace one result by hand. In Phase 2, recover a conditional probability two ways. In Phase 3, recover a difference and its units from the unrounded estimates. Match sample counts, rounding, contrast direction and CI endpoints across notebook, CSV and PDF.
3. Inspect the PDF. Use real exported plots and tables. Check page breaks, labels, units, group sizes, weights, sources and legibility. Every table or graph should have an interpretation in your own words. Open it outside your editor to catch lost images.
4. Update the project documentation. Record the real run order, versions, seeds, input files and output paths. Preserve existing notes and distinguish completed work from planned steps. Use git status --short and git diff --stat to inspect changes. Stage named files deliberately. Check git diff --cached --name-only for data files, local paths, private information and unrelated work.
5. Keep a meaningful history. Commit preparation, analysis and reporting as they are completed. Verify the phase files at the intended commit. No raw or large datasets should appear in GitHub or the CW ZIP unless the course team explicitly requires them.
Verify the GitHub version and tag
These commands are for the student working in the correct local clone with permission to publish. The review did not push files, create tags or upload anything to CW. Start with read-only checks.
git remote -v
git status --short --branch
git log -5 --oneline
git ls-remote --heads --tags origin
git tag --list
Look for refs/tags/phase-1 separately from refs/heads/phase-1. For any phase that already has a published tag, check its commit before acting. Preserve the existing tag. Follow the TA's instructions for late corrections.

For a new tag, first commit the reviewed files on the intended working branch. Verify origin, the branch and the exact submission commit. The following example for Phase 2 assumes the correct commit is HEAD, the tag is absent, and the course accepts the submission. Run one command at a time and stop if a check fails.
git show --stat HEAD
git push origin HEAD
git tag -a phase-2 HEAD -m "Phase 2 probability and distributions"
git push origin refs/tags/phase-2
git ls-remote --tags origin "refs/tags/phase-2*"
git rev-parse "refs/tags/phase-2^{commit}"
Use phase-3 for the inference submission. For a missing historical phase-1 tag, confirm the correct submitted commit with the timestamp and CW record. Use that verified commit instead of blindly using today's HEAD. Use the full tag reference when pushing because a branch already shares the Phase 1 name. Compare the resolved commit with the one shown for the GitHub tag.
Prepare the CW ZIP and defense
- [ ] Follow the latest CW instructions for the archive. From the same reviewed version, include the required PDF, all project code, notebooks, final figures and tables, project card, setup guides and dependency information. Exclude the virtual environment, caches, Git internals, raw XPT files and local participant extracts.
- [ ] Extract the ZIP to an empty folder and check it opens. Verify the guide explains how to restore the missing public inputs and rerun. Check the GitHub tag and keep the CW receipt. The documentation bundle alone is not a course submission.
- [ ] Rehearse a short explanation of why the 1,159 and 1,110 samples differ, why a boundary code can classify short sleep, why each Bayes denominator changes, and why the survey design matters for a CI.
- [ ] Be ready to explain what the primary p-value means, why an omnibus result cannot locate a difference, and what an 11-minute descriptive gap can and cannot tell us. Brief pp. 19–20 describe individual work and the defense multiplier.
References
- Teaching team, From Statistical Foundations to Reproducible Research, Fall 1405. See pp. 4–6 for timing and registration, pp. 6–8 for Phase 1, pp. 8–10 for Phase 2, pp. 10–13 for Phase 3 and pp. 18–21 for delivery, interpretation and defense.
- Reviewed repository · Phase 1 report source · Original results tables.
- CDC cycle overview · Weighting · Variance estimation and subpopulations · Adult sleep recommendations.
- Data guide and codebooks · Project coding rules.
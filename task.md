# Phase 2 Task Checklist — NHANES Smoking and Sleep

**Project:** Cigarette Smoking and Sleep Patterns Among U.S. Adults  
**Path:** A — NHANES August 2021–August 2023  
**Phase:** 2 — Probability and Probability Distributions  
**Official deadline:** 27 Aban 1405 (November 18, 2026)  
**Phase value:** 15.5 points out of 100  
**Status:** Not started

## Ground rules

- [ ] Keep the research question and population consistent with Phase 1: U.S. adults aged 20+, comparing current and non-current cigarette smokers.
- [ ] Reuse and verify the Phase 1 selection logic (final primary-analysis sample: 7,615; current smokers: 1,131; non-current smokers: 6,484).
- [ ] Explicitly state the denominator, missing-data handling, and whether each estimate is unweighted or interview-weighted.
- [ ] Treat empirical proportions as estimates from observed survey data, not automatically as exact U.S. population probabilities.
- [ ] Preserve Phase 1 outputs and analyses; implement Phase 2 separately.
- [ ] Do **not** add formal hypothesis tests, confidence intervals, bootstrap, or causal claims to satisfy Phase 2; those belong to later phases.

## Task 1 — Set up Phase 2 workspace and reproducible data (done)

- [ ] Create `notebooks/phase2_probability.ipynb` (or an equivalently named Python analysis script).
- [ ] Create output locations such as `reports/phase2/`, `reports/tables/phase2/`, and `figures/phase2/`.
- [ ] Load the required source files: `DEMO_L.xpt`, `SMQ_L.xpt`, and `SLQ_L.xpt` from the local `data/` directory.
- [ ] Merge using unique `SEQN` identifiers, then reproduce the Phase 1 cleaning and smoking-status classification.
- [ ] Confirm the 7,615-row primary sample and correct group counts; investigate any mismatch before proceeding.
- [ ] Retain and inspect `RIDAGEYR`, `RIAGENDR`, `SLD012`, `WTINT2YR`, `SDMVSTRA`, and `SDMVPSU`.
- [ ] Confirm weight positivity, variable coding, and valid denominators for every new derived variable.
- [ ] Record the chosen Python package versions and a random seed for any illustrative random simulation.

**Output:** Reproducible Phase 2 notebook and a verified analytical dataset reconstructed from original files.

## Task 2 — Define probability events and random variables [Official common requirement 1]

- [ ] Define the observational unit: a single eligible NHANES adult.
- [ ] Define event **A**: the respondent is a current cigarette smoker.
- [ ] Define event **B**: the respondent reports usual weekday/workday sleep **below 7 hours** (`SLD012 < 7`). Document why this threshold is chosen and how the boundary-coded values were handled.
- [ ] Define random variable **X**: usual weekday/workday sleep duration in hours (`SLD012`), a quantitative measurement recorded in half-hour increments.
- [ ] Define binary indicators `I_A` and `I_B`; state their possible values (0 or 1).
- [ ] State clearly that all probabilities refer to the same primary-analysis population, unless a different denominator is explicitly identified.
- [ ] Write these definitions in mathematical notation and plain English in the notebook and report.

**Output:** A definitions table and event notation suitable for the report.

## Task 3 — Marginal and joint probabilities [Official common requirement 2]

- [ ] Construct the 2×2 contingency table of **current smoking (A)** by **sleep below 7 hours (B)**, including cell counts and denominators.
- [ ] Calculate unweighted `P(A)`, `P(B)`, `P(A ∩ B)`, and complementary probabilities.
- [ ] Calculate the corresponding interview-weighted empirical probabilities using `WTINT2YR` and explicitly label the estimates as weighted.
- [ ] Check that the four mutually exclusive joint-cell probabilities sum to 1 (within rounding error).
- [ ] Create an interpretable labeled contingency/probability table or heatmap.
- [ ] Interpret the marginal and joint probabilities in the context of smoking and sleep.

**Output:** Marginal/joint probability tables and one visualization.

## Task 4 — Conditional probabilities [Official common requirement 3]

- [ ] Compute `P(B | A)`: probability of sleep below 7 hours among current smokers.
- [ ] Compute `P(B | Aᶜ)`: probability of sleep below 7 hours among non-current smokers.
- [ ] Optionally compute `P(A | B)` and `P(A | Bᶜ)` to illustrate that reversing the condition answers a different question.
- [ ] Calculate at least **two** conditional probabilities with explicit numerators and denominators.
- [ ] Compare the unweighted conditional values; calculate weighted counterparts where appropriate.
- [ ] Plot conditional proportions using clearly labeled axes, group sizes, and weight status.
- [ ] Explain how conditioning changes the relevant reference population.

**Output:** Conditional-probability calculations, table, figure, and interpretation.

## Task 5 — Assess independence conceptually [Official common requirement 4]

- [ ] Compare `P(A ∩ B)` with `P(A)P(B)` using the same weighting convention.
- [ ] Independently compare `P(B | A)` with `P(B)` or `P(B | Aᶜ)`.
- [ ] Explain whether observed probabilities appear compatible with independence, based on their magnitude and differences.
- [ ] Discuss why apparent empirical dependence is **not** a formal significance test or causal finding.
- [ ] Note that NHANES's clustered, stratified sampling does not justify treating actual participant responses as independent simple-random draws.

**Output:** Short numeric independence check and cautious interpretation.

## Task 6 — Discrete variable and binomial model [Official common requirement 5 and NHANES-specific A.2]

- [ ] Define a Bernoulli variable **Y** that equals 1 if an eligible respondent reports sleep below 7 hours, and 0 otherwise.
- [ ] Choose a fixed hypothetical subgroup/sample size `n` (e.g., 20) and define **K** as the number of respondents with `Y = 1`.
- [ ] Use an explicitly chosen empirical probability `p` for the illustration and write the hypothetical `K ~ Binomial(n, p)` model.
- [ ] Calculate theoretical `P(K = k)` values, `E[K] = np`, and `Var(K) = np(1-p)`.
- [ ] Build a table and bar chart of the theoretical binomial probability mass function; confirm probabilities sum to 1.
- [ ] Implement the NHANES-specific requirement: compare the theoretical binomial count distribution with observed counts in **equal-size subsamples**.
- [ ] State precisely how any subsamples were constructed; if they are generated by repeated random sampling from the empirical data, distinguish that illustrative resampling from the survey's original sampling process and from Phase 3 bootstrap inference.
- [ ] Explain the fixed `n`, identical `p`, independent trials, and binary-outcome assumptions; explicitly discuss why NHANES stratification, clustering, unequal selection probabilities, and without-replacement sampling complicate a literal binomial interpretation.
- [ ] Conclude whether the binomial model is a useful approximation **under specified assumptions**, not a verified NHANES sampling distribution.

**Output:** Binomial mathematics, PMF figure, empirical-versus-theoretical count comparison, and assumption discussion.

## Task 7 — Continuous variable and normal approximation [Official common requirement 6 and NHANES-specific A.3]

- [ ] Treat **X = SLD012** as a quantitative sleep-duration measurement, noting its half-hour discreteness and bounded-range handling.
- [ ] Calculate group or overall empirical mean, standard deviation, skewness, and selected quantiles for the chosen analytical sample.
- [ ] Plot the sleep-duration histogram with a fitted normal density **on a compatible density scale**.
- [ ] Make a normal Q–Q plot (recommended as the additional appropriate diagnostic).
- [ ] Discuss the central shape, tail behavior, outliers/boundaries, heaping at half-hour values, and skewness.
- [ ] Assess whether a normal approximation is reasonable; do not equate a large sample or a bell-shaped plot with exact normality.
- [ ] Explain that this exercise examines the **distribution of individual sleep measurements**, not the sampling distribution of the sample mean.
- [ ] State if the plots are unweighted and that their shapes are not automatically nationally representative.

**Output:** Histogram-with-normal-overlay, Q–Q plot, and interpretation.

## Task 8 — Expectation and variance [Official common requirement 7]

- [ ] Define the empirical probability mass over the recorded values of **X** (or use an explicit grouped approximation).
- [ ] Calculate `E[X] = Σ_x x·P(X=x)` and `Var(X) = Σ_x (x−E[X])²·P(X=x)` using consistent probability weights.
- [ ] Verify the identities against direct array-based calculations, making clear whether the empirical variance uses denominator `n` or the sample variance uses `n−1`.
- [ ] Calculate/interpret the variance and standard deviation in hours² and hours, respectively.
- [ ] For the Bernoulli outcome **Y**, optionally verify `E[Y] = p` and `Var(Y) = p(1-p)`.
- [ ] When reporting weighted expectation/variance, use the survey weights consistently and distinguish descriptive weighted variance from design-adjusted inferential variance.

**Output:** Formula-based calculations, code checks, and real-world interpretation.

## Task 9 — Two random variables and covariance [Official common requirement 8]

- [ ] Choose two quantitative variables observed on the same participants: **age (`RIDAGEYR`)** and **weekday sleep duration (`SLD012`)**.
- [ ] Verify numeric coding, valid pairwise rows, and the number of complete paired observations.
- [ ] Make a scatterplot of age versus sleep duration (consider transparency or sampled points to reduce overplotting).
- [ ] Calculate the empirical covariance and indicate whether using population-style `1/n` or sample `1/(n−1)` normalization.
- [ ] Explain the sign and units (years × hours), and note that covariance magnitude depends on variable scales.
- [ ] Optionally show the comparison by current smoking status, without treating it as adjusted inference.
- [ ] Avoid formal correlation inference or causal interpretation; these are not required in this phase.

**Output:** Labeled scatterplot, covariance value, and interpretation.

## Task 10 — Bayes' theorem if appropriate [Official common requirement 9]

- [ ] Check whether reversing a smoking/sleep conditional probability gives a meaningful interpretation (e.g., `P(A | B)` from `P(B | A)`, `P(A)`, and `P(B)`).
- [ ] Because this project has well-defined binary events, use Bayes' rule to calculate and interpret the reverse conditional probability: `P(A | B) = P(B | A)P(A)/P(B)`.
- [ ] Validate it against the equivalent direct empirical count calculation.
- [ ] Use consistently weighted or unweighted probabilities within each equation.
- [ ] Explicitly distinguish this probability identity applied to empirical counts from a Bayesian model with an externally specified prior.
- [ ] If this Bayes exercise becomes unsuitable for an approved change in project design, document why and seek teaching-team approval before substituting an equivalent probability exercise.

**Output:** Bayes equation, cross-check, and interpretation.

## Task 11 — NHANES subgroup conditional probabilities [Official Path A requirement A.1]

- [ ] Define **at least two** appropriate subgroups in advance using `RIAGENDR` (e.g., women and men) **or** prespecified age groups using `RIDAGEYR`.
- [ ] Calculate `P(B | subgroup)` for each subgroup and report numerator, denominator, and empirical probability.
- [ ] For closer alignment with the research question, also calculate `P(B | A, subgroup)` and/or `P(B | Aᶜ, subgroup)` if subgroup sample sizes permit.
- [ ] Report the sample sizes and any missingness introduced by the subgroup variable.
- [ ] Explain differences descriptively without claiming they are statistically significant.

**Output:** At least one two-subgroup comparison table and, preferably, a chart.

## Task 12 — Sampling-weight effects on an empirical probability [Official Path A requirement A.4]

- [ ] Select one well-defined probability such as `P(B)` or `P(B | A)`.
- [ ] Calculate it unweighted with counts and weighted with `WTINT2YR` over the **same eligible domain**.
- [ ] Create a comparison table with sample/domain size, unweighted percentage, weighted percentage, and percentage-point difference.
- [ ] Interpret why unequal survey selection probabilities and adjustments can change an empirical probability estimate.
- [ ] Explain that simple use of weights does not by itself correct for the study's complete-case selection or yield design-adjusted uncertainty.
- [ ] Reference `SDMVSTRA` and `SDMVPSU` as important for later design-aware variance estimation.

**Output:** Weighted-versus-unweighted comparison and sampling interpretation.

## Task 13 — Check results and ensure reproducibility

- [ ] Recompute key empirical probabilities by two methods (e.g., contingency-table divisions versus Boolean means).
- [ ] Confirm denominators are nonzero and each probability lies between 0 and 1.
- [ ] Confirm probabilities over a complete partition sum to 1 within rounding error.
- [ ] Check that `P(A ∩ B) ≤ min(P(A), P(B))` and conditional probability identities hold.
- [ ] Validate expectation/variance results against direct calculations and binomial PMF sums.
- [ ] Check that plotted captions match the actual sample, axes, weighting, and numerical output.
- [ ] Restart the notebook kernel and run all cells from top to bottom, using only documented local datasets and dependencies.
- [ ] Save final charts and tables into stable output paths; remove exploratory or misleading plots from the submission.

**Output:** Fully rerunnable notebook with internally consistent results.

## Task 14 — Write the Phase 2 report

- [ ] Draft `reports/phase2.md` and prepare the final `reports/phase2.pdf` (the **PDF location is explicitly required** by the project brief).
- [ ] Introduce the research question, NHANES source, units, sample selection, definitions of A/B/X/Y, and survey-weight choices.
- [ ] Explain marginal/joint/conditional probabilities, Bayes' rule, and the conceptual independence comparison.
- [ ] Include the binomial model, empirical count comparison, assumptions, and limitations.
- [ ] Include the normal approximation, histogram/Q–Q diagnostics, and interpretation.
- [ ] Report expectation, variance, covariance, subgroup comparisons, and weighted-versus-unweighted probability comparison.
- [ ] Include numbered tables/figures, equations, units, denominators, and a short interpretation after each result.
- [ ] Clearly identify which calculations are weighted and which are unweighted; distinguish descriptive probabilities from formal population inference.
- [ ] Describe survey design, self-report, complete-case bias, threshold choice, and binomial/normal modeling limitations.
- [ ] Cite official NHANES dataset codebooks and the NHANES 2021–2023 survey/weighting guidance already collected for Phase 1.
- [ ] Ensure the report remains consistent with Phase 1, contains no invented results, and does not make causal or significance claims.

**Output:** `reports/phase2.pdf` plus Markdown source and referenced figures/tables.

## Task 15 — Repository documentation, Git, and submission

- [ ] Update `README.md` with Phase 2 methods, results summary, how to run the new notebook, and paths to deliverables.
- [ ] Update `PROJECT_CARD.md` only if needed to document additional derived variables/events or a clarified analytical scope.
- [ ] Update `requirements.txt` for packages actually imported (e.g., `scipy` only if the normal Q–Q plot or probability functions require it), and test the environment.
- [ ] Verify `.gitignore` excludes raw XPT data, virtual environments, and temporary files while tracking notebooks, figures, reports, and tables.
- [ ] Resolve any outstanding Phase 1 Git staging/remote-history concerns **before** committing; check whether previously committed raw datasets need separate history cleanup.
- [ ] Check `git status`, stage only the intended project changes, and inspect staged file names/diffs.
- [ ] Commit the completed Phase 2 analysis and documentation with a meaningful commit message.
- [ ] Create the exact `phase-2` Git tag **only after** the final commit is correct.
- [ ] Push the intended branch and tag to the correct remote repository; verify they appear remotely.
- [ ] Prepare any required course-platform archive/submission, excluding local virtual environments and unnecessary raw files unless the instructor explicitly requires them.
- [ ] Verify `reports/phase2.pdf`, reproducible analysis code, final tables/figures, and `phase-2` tag before marking Phase 2 complete.

**Official Phase 2 deliverables:** `reports/phase2.pdf`, probability-analysis code, final tables and figures, Git tag `phase-2`.

## Optional improvements (not required for Phase 2)

- [ ] Show the comparison using a second reasonable sleep threshold and explain why results change.
- [ ] Illustrate how subgroup differences can affect marginal versus conditional probabilities (without formal adjustment claims).
- [ ] Add a small glossary of probability notation to make the report easier to follow.

## Final acceptance checklist

- [ ] All **9 general Phase 2 requirements** are addressed in code and report.
- [ ] All **4 additional Path A / NHANES requirements** are addressed in code and report.
- [ ] The notebook runs cleanly on the documented data and environment.
- [ ] All table and figure values are independently cross-checked.
- [ ] `reports/phase2.pdf` opens correctly and contains the final analysis.
- [ ] The repository's documentation and tracked files are clean.
- [ ] `phase-2` points at the completed submission commit.
- [ ] The required submission has been uploaded or verified according to course instructions.

---

**Source:** `amarpr.pdf`, Section 6, “Phase 2 — Probability and Probability Distributions,” especially its nine common tasks, four NHANES/Path A tasks, and stated deliverables. The example events, variables, workflow, and directory organization above are project-specific implementation choices, not mandatory formulas prescribed by the handout.

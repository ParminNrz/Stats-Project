
## NHANES Dataset Variables Relevant to Our Project

### 1. Demographics — `DEMO_L.xpt`

| Variable | Meaning | Why We Need It |
|---|---|---|
| `SEQN` | Participant identifier | Merge datasets |
| `RIDAGEYR` | Age in years | Select adults aged 20+ |
| `RIAGENDR` | Sex | Compare demographic groups |
| `WTINT2YR` | Interview sampling weight | Population estimates |
| `WTMEC2YR` | Examination sampling weight | Analyses involving MEC data |
| `SDMVSTRA` | Survey stratum | Correct statistical uncertainty |
| `SDMVPSU` | Primary sampling unit | Correct statistical uncertainty |
| `DMDEDUC2` | Education level | Possible confounder |
| `INDFMPIR` | Family income-to-poverty ratio | Possible confounder |

**Note:** Additional demographic variables are optional. We do not need all 27 columns for the primary analysis.

**Official documentation:** [CDC — DEMO_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm)

---

### 2. Cigarette Smoking — `SMQ_L.xpt`

| Variable | Meaning |
|---|---|
| `SMQ020` | Smoked at least 100 cigarettes in lifetime |
| `SMQ040` | Currently smokes every day, some days, or not at all |
| `SMD641` | Number of days smoked in the past 30 days |
| `SMD650` | Cigarettes per smoking day |
| `SMD100MN` | Usually smokes menthol or non-menthol cigarettes |

**Important considerations:**

- `SMQ040` is asked only of participants who meet certain conditions based on `SMQ020`. Therefore, a missing `SMQ040` response does not necessarily mean smoking status is unknown.
- `SMD641` has only 268 responses in the documented numeric range of 0–30 days, plus a few other coded responses. We will treat this as an optional variable and verify questionnaire eligibility before analyzing it.

**Official documentation:** [CDC — SMQ_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm)

---

### 3. Sleep — `SLQ_L.xpt`

| Variable | Meaning |
|---|---|
| `SLD012` | Usual weekday/workday sleep duration |
| `SLD013` | Usual weekend sleep duration |
| `SLQ300` | Weekday sleep time |
| `SLQ310` | Weekday wake time |
| `SLQ320` | Weekend sleep time |
| `SLQ330` | Weekend wake time |

**Important considerations:**

- Sleep duration is derived from self-reported sleep and wake times.
- Sleep duration is rounded to half-hour increments.
- Sleep and wake times require careful handling because clock times wrap around at midnight.

**Official documentation:** [CDC — SLQ_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm)

---

### 4. Household Smoking — `SMQFAM_L.xpt`

| Variable | Meaning |
|---|---|
| `SMD460` | Number of household members who smoke tobacco |
| `SMD470` | Number of household members who smoke inside the home |

**Important considerations:**

- These variables group two or more smokers into one category.
- Therefore, they should be treated as **ordinal categorical variables**, not exact numerical counts.
- We will use them for exploratory analysis of household smoking conditions and sleep patterns.

**Official documentation:** [CDC — SMQFAM_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQFAM_L.htm)

---

### 5. Recent Tobacco Use — `SMQRTU_L.xpt`

| Variable | Meaning |
|---|---|
| `SMQ681` | Smoked tobacco in the past five days |
| `SMQ690A` | Used cigarettes in the past five days |
| `SMQ710` | Number of days cigarettes were smoked in the past five days |
| `SMQ720` | Cigarettes per smoking day in the past five days |
| `SMQ846` | Used e-cigarettes in the past five days |
| `SMQ849` | Number of days e-cigarettes were used in the past five days |

**Important considerations:**

- This dataset will be used only for optional exploratory analyses.
- It contains information collected through an examination-center questionnaire.
- Questionnaire eligibility and survey-weight requirements must be considered separately.

**Official documentation:** [CDC — SMQRTU_L](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQRTU_L.htm)

---

### 6. Variables Excluded From Our Study

The following variables are present in `SMQ_L.xpt` but are not relevant to our target population:

| Variable | Meaning | Reason for Exclusion |
|---|---|---|
| `SMQ621` | Lifetime cigarette consumption among adolescents | Intended for ages 12–17 |
| `SMD630` | Age when an adolescent first smoked a whole cigarette | Intended for ages 12–17 |

Our study focuses on **U.S. adults aged 20 years and older**, so these variables will not be included.

---

### 7. Summary of Our Variable Selection

**Primary analysis:**
- Smoking status: `SMQ020`, `SMQ040`
- Weekday sleep duration: `SLD012`

**Secondary analysis:**
- Cigarettes per smoking day: `SMD650`
- Smoking frequency: `SMD641`
- Weekend sleep duration: `SLD013`
- Sleep and wake schedules: `SLQ300`, `SLQ310`, `SLQ320`, `SLQ330`

**Exploratory analysis:**
- Menthol cigarette use: `SMD100MN`
- Household smoking: `SMD460`, `SMD470`
- Recent cigarette and e-cigarette use: selected `SMQRTU_L` variables

**Demographic and survey-design variables:**
- Participant ID: `SEQN`
- Age: `RIDAGEYR`
- Sex: `RIAGENDR`
- Education: `DMDEDUC2`
- Income-to-poverty ratio: `INDFMPIR`
- Survey weights: `WTINT2YR`, `WTMEC2YR`
- Survey design: `SDMVSTRA`, `SDMVPSU`

The final selection of variables will depend on questionnaire eligibility, missing-data patterns, sample size, and the requirements of each analysis.

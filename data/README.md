# Rebuilding the NHANES samples

Use the August 2021 to August 2023 public release from CDC/NCHS. The project records the original download on November 2, 2026. Each codebook below links to its SAS transport file. Save the original files here with the listed names. Keep the XPT files and any participant extracts out of Git and the course archive.

| File and codebook | Rows | Purpose |
|---|---:|---|
| [DEMO_L.xpt](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DEMO_L.htm) | 11,933 | Age, interview weight, stratum and PSU |
| [SMQ_L.xpt](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQ_L.htm) | 9,015 | Lifetime use, current smoking and cigarettes per smoking day |
| [SLQ_L.xpt](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SLQ_L.htm) | 8,501 | Usual weekday or workday sleep |
| [SMQFAM_L.xpt](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQFAM_L.htm) | 11,933 | Household smoking, Phase 1 exploration only |
| [SMQRTU_L.xpt](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SMQRTU_L.htm) | 7,199 | Recent tobacco use, Phase 1 exploration only |

Run the notebooks in the [project guide](../README.md) from fresh kernels. Phase 1 reads all five files. Later phases rebuild the sample from the first three with [prepare.py](../src/prepare.py).

1. Check that each file has one nonmissing `SEQN` per person. Start with demographics and left join both questionnaires on that ID. Keep the full interview table for survey analysis. All 7,809 adults aged 20 or older match both files.
2. Use `SMQ020 = 2` for never-established smokers. The missing follow-up is expected for them. With `SMQ020 = 1`, use `SMQ040 = 1 or 2` for current and `3` for former. Leave unclassified responses out of both groups. The 29 exclusions include 7 refusals, 7 unknown answers and 15 missing responses. Combine former and never-established for the comparison group.
3. Among 7,780 classified adults, 96 lack `SLD012`. The remaining 7,684 include 33 values coded 2 (under 3 hours) and 36 coded 14 (at least 14 hours). These ranges determine the under-seven event. Only the sensitivity analysis of means approximates them by their codes.
4. Use half-hour values from 3 to 13.5 for the main 7,615 adults. Expect 1,131 current, 2,008 former and 4,476 never-established smokers. Use `WTINT2YR` for weighted summaries. Retain `SDMVSTRA` and `SDMVPSU` together for survey inference. Optional demographic missingness does not change this sample.
5. For intensity, keep published `SMD650` values 1 through 95 for current smokers only. The endpoints mean one or fewer and 95 or more. Exclude missing, refused (777) and unknown (999) counts from this calculation. Expect 1,159 valid counts among 1,183 adult current smokers before sleep restrictions, and 1,110 complete pairs afterward.

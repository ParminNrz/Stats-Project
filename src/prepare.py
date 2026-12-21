"""Rebuild the interview table for Phases 2 and 3 from the three public XPT files."""

from pathlib import Path

import pandas as pd


def short_sleep(hours):
    """Code under seven as 1, seven or more as 0, and missing as missing."""
    return hours.astype("Float64").lt(7).astype("Int64")


def prepare_interviews(data_dir):
    """Return one row per DEMO participant, with original codes and domain flags."""
    data_dir = Path(data_dir)
    demo = pd.read_sas(data_dir / "DEMO_L.xpt", format="xport", encoding="infer")
    smoking = pd.read_sas(data_dir / "SMQ_L.xpt", format="xport", encoding="infer")
    sleep = pd.read_sas(data_dir / "SLQ_L.xpt", format="xport", encoding="infer")

    for table in [demo, smoking, sleep]:
        assert table["SEQN"].notna().all() and table["SEQN"].is_unique

    people = demo.copy()
    for questionnaire in [smoking, sleep]:
        people = people.merge(questionnaire, on="SEQN", how="left", validate="one_to_one")
        assert people["SEQN"].is_unique and len(people) == len(demo)
        adult_ids = people.loc[people["RIDAGEYR"] >= 20, "SEQN"]
        assert adult_ids.isin(questionnaire["SEQN"]).all()

    people["adult"] = people["RIDAGEYR"] >= 20
    lifetime = people["SMQ020"]
    now = people["SMQ040"]
    # A skipped follow-up is expected for those who never reached 100 cigarettes.
    people["smoking_status"] = "Unknown"
    people.loc[lifetime == 2, "smoking_status"] = "Never-established"
    people.loc[(lifetime == 1) & now.isin([1, 2]), "smoking_status"] = "Current"
    people.loc[(lifetime == 1) & (now == 3), "smoking_status"] = "Former"

    people["smoking_group"] = people["smoking_status"].map({
        "Current": "Current",
        "Former": "Non-current",
        "Never-established": "Non-current",
    })
    people["known_smoking"] = people["smoking_group"].notna()
    people["current_smoker"] = people["smoking_group"].map({"Current": 1, "Non-current": 0}).astype("Int64")

    hours = people["SLD012"]
    people["boundary_sleep"] = hours.isin([2, 14])
    numeric_sleep = hours.between(3, 13.5) & (2 * hours % 1 == 0)
    assert (hours.isna() | people["boundary_sleep"] | numeric_sleep).all()
    people["in_sensitivity"] = people["adult"] & people["known_smoking"] & hours.notna()
    people["in_main"] = people["in_sensitivity"] & numeric_sleep
    # Code 2 is below seven and 14 is above it, even though neither is exact.
    people["short_sleep"] = short_sleep(hours)

    current_adult = people["adult"] & (people["smoking_status"] == "Current")
    people["in_intensity"] = current_adult & people["SMD650"].between(1, 95)
    people["in_pairs"] = people["in_main"] & people["in_intensity"]
    people["cigarettes_per_day"] = people["SMD650"].where(people["in_intensity"])
    return people

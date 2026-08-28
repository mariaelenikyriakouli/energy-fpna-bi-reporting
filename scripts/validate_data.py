from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def fail(message):
    raise SystemExit("DATA QUALITY FAILURE: " + message)

def main():
    fact = pd.read_csv(ROOT / "data" / "raw" / "fact_financials.csv")
    accounts = pd.read_csv(ROOT / "data" / "dimensions" / "dim_account.csv")
    bus = pd.read_csv(ROOT / "data" / "dimensions" / "dim_business_unit.csv")
    regions = pd.read_csv(ROOT / "data" / "dimensions" / "dim_region.csv")
    cc = pd.read_csv(ROOT / "data" / "dimensions" / "dim_cost_center.csv")

    if fact["TransactionID"].duplicated().any():
        fail("Duplicate TransactionID")
    if not set(fact["Scenario"]).issubset({"Actual","Budget","Forecast"}):
        fail("Unexpected Scenario")
    if not set(fact["AccountCode"].astype(str)).issubset(set(accounts["AccountCode"].astype(str))):
        fail("Unmapped account")
    if not set(fact["BusinessUnitKey"]).issubset(set(bus["BusinessUnitKey"])):
        fail("Unmapped business unit")
    if not set(fact["RegionKey"]).issubset(set(regions["RegionKey"])):
        fail("Unmapped region")
    if not set(fact["CostCenterKey"]).issubset(set(cc["CostCenterKey"])):
        fail("Unmapped cost center")
    if fact["AmountEUR"].isna().any():
        fail("Missing financial amount")

    print(f"PASS: {len(fact):,} financial rows validated.")

if __name__ == "__main__":
    main()

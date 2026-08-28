"""
Deterministic synthetic data generator.
Portfolio project: Energy FP&A & Business Intelligence Reporting
Author: Maria Eleni Kyriakouli
"""

from pathlib import Path
from datetime import date, timedelta
from collections import defaultdict
import csv, random

ROOT = Path(__file__).resolve().parents[1]
random.seed(42)

ACCOUNTS = [{'AccountCode': '4000', 'Account': 'Electricity Sales', 'PnLGroup': 'Revenue', 'PnLSection': 'Revenue', 'DisplayOrder': 10}, {'AccountCode': '4010', 'Account': 'Natural Gas Sales', 'PnLGroup': 'Revenue', 'PnLSection': 'Revenue', 'DisplayOrder': 20}, {'AccountCode': '4020', 'Account': 'Energy Services Revenue', 'PnLGroup': 'Revenue', 'PnLSection': 'Revenue', 'DisplayOrder': 30}, {'AccountCode': '5000', 'Account': 'Energy Procurement', 'PnLGroup': 'COGS', 'PnLSection': 'Cost of Sales', 'DisplayOrder': 40}, {'AccountCode': '5010', 'Account': 'Network & Balancing Fees', 'PnLGroup': 'COGS', 'PnLSection': 'Cost of Sales', 'DisplayOrder': 50}, {'AccountCode': '6000', 'Account': 'Payroll', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 60}, {'AccountCode': '6010', 'Account': 'Logistics & Fleet', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 70}, {'AccountCode': '6020', 'Account': 'Marketing & Commercial', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 80}, {'AccountCode': '6030', 'Account': 'IT & Systems', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 90}, {'AccountCode': '6040', 'Account': 'Facilities & Utilities', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 100}, {'AccountCode': '6050', 'Account': 'Professional Services', 'PnLGroup': 'OPEX', 'PnLSection': 'Operating Expenses', 'DisplayOrder': 110}, {'AccountCode': '7000', 'Account': 'Depreciation & Amortization', 'PnLGroup': 'D&A', 'PnLSection': 'Depreciation', 'DisplayOrder': 120}]
BUS = [{'BusinessUnitKey': 1, 'BusinessUnit': 'Retail Supply', 'BUCode': 'RET', 'Weight': 1.25}, {'BusinessUnitKey': 2, 'BusinessUnit': 'Power Trading', 'BUCode': 'PWR', 'Weight': 1.15}, {'BusinessUnitKey': 3, 'BusinessUnit': 'Natural Gas', 'BUCode': 'GAS', 'Weight': 1.05}, {'BusinessUnitKey': 4, 'BusinessUnit': 'Energy Services', 'BUCode': 'ESE', 'Weight': 0.72}]
REGIONS = [{'RegionKey': 1, 'Region': 'Attica', 'Weight': 1.35}, {'RegionKey': 2, 'Region': 'Northern Greece', 'Weight': 0.95}, {'RegionKey': 3, 'Region': 'Central Greece', 'Weight': 0.82}, {'RegionKey': 4, 'Region': 'Islands & South', 'Weight': 0.7}]
COST_CENTERS = [{'CostCenterKey': 1, 'CostCenter': 'Retail Operations', 'CostCenterCode': 'CC-RET'}, {'CostCenterKey': 2, 'CostCenter': 'Trading Desk', 'CostCenterCode': 'CC-TRD'}, {'CostCenterKey': 3, 'CostCenter': 'Gas Operations', 'CostCenterCode': 'CC-GAS'}, {'CostCenterKey': 4, 'CostCenter': 'Energy Services Delivery', 'CostCenterCode': 'CC-ESE'}, {'CostCenterKey': 5, 'CostCenter': 'Corporate Finance', 'CostCenterCode': 'CC-FIN'}, {'CostCenterKey': 6, 'CostCenter': 'IT & Digital', 'CostCenterCode': 'CC-IT'}, {'CostCenterKey': 7, 'CostCenter': 'Commercial & Marketing', 'CostCenterCode': 'CC-COM'}, {'CostCenterKey': 8, 'CostCenter': 'Operations & Facilities', 'CostCenterCode': 'CC-OPS'}]
CC_BY_ACCOUNT = {'4000': {1: 1, 2: 2, 3: 3, 4: 4}, '4010': {1: 1, 2: 2, 3: 3, 4: 4}, '4020': {1: 1, 2: 2, 3: 3, 4: 4}, '5000': {1: 1, 2: 2, 3: 3, 4: 4}, '5010': {1: 8, 2: 8, 3: 8, 4: 8}, '6000': {1: 5, 2: 5, 3: 5, 4: 5}, '6010': {1: 8, 2: 8, 3: 8, 4: 8}, '6020': {1: 7, 2: 7, 3: 7, 4: 7}, '6030': {1: 6, 2: 6, 3: 6, 4: 6}, '6040': {1: 8, 2: 8, 3: 8, 4: 8}, '6050': {1: 5, 2: 5, 3: 5, 4: 5}, '7000': {1: 5, 2: 5, 3: 5, 4: 5}}
BASE_AMOUNT = {'4000': 820000, '4010': 590000, '4020': 315000, '5000': -760000, '5010': -175000, '6000': -125000, '6010': -67000, '6020': -42000, '6030': -31000, '6040': -24000, '6050': -23000, '7000': -29000}
ACCOUNT_BU_MULTIPLIER = {'4000': {1: 1.3, 2: 1.55, 3: 0.35, 4: 0.35}, '4010': {1: 0.85, 2: 0.25, 3: 1.75, 4: 0.25}, '4020': {1: 0.35, 2: 0.15, 3: 0.25, 4: 2.2}, '5000': {1: 1.25, 2: 1.5, 3: 1.1, 4: 0.4}, '5010': {1: 1.2, 2: 1.15, 3: 1.0, 4: 0.65}, '6000': {1: 1.1, 2: 0.95, 3: 0.95, 4: 1.2}, '6010': {1: 1.05, 2: 0.85, 3: 1.1, 4: 1.15}, '6020': {1: 1.35, 2: 0.6, 3: 0.8, 4: 1.25}, '6030': {1: 1.15, 2: 1.05, 3: 1.0, 4: 1.1}, '6040': {1: 1.05, 2: 0.95, 3: 1.0, 4: 1.1}, '6050': {1: 1.1, 2: 1.05, 3: 0.95, 4: 1.0}, '7000': {1: 1.05, 2: 1.1, 3: 1.0, 4: 1.15}}
ACTUAL_2026_FACTOR = {'4000': 1.034, '4010': 1.028, '4020': 1.045, '5000': 1.055, '5010': 1.085, '6000': 1.047, '6010': 1.185, '6020': 0.985, '6030': 1.055, '6040': 1.145, '6050': 1.075, '7000': 1.01}
FORECAST_2026_FACTOR = {'4000': 1.025, '4010': 1.018, '4020': 1.055, '5000': 1.045, '5010': 1.065, '6000': 1.042, '6010': 1.135, '6020': 0.99, '6030': 1.035, '6040': 1.11, '6050': 1.05, '7000': 1.01}
COMPANY = 'Aegean Energy Holdings (Synthetic Case Study)'

def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def seasonality(month, account_code):
    winter = {1:1.16,2:1.12,3:1.05,4:0.98,5:0.94,6:0.96,7:1.03,8:1.05,9:0.98,10:1.00,11:1.07,12:1.15}
    if account_code in ("4000","4010","5000","5010"):
        return winter[month]
    if account_code == "4020":
        return {1:0.92,2:0.94,3:0.98,4:1.00,5:1.04,6:1.07,7:1.03,8:0.95,9:1.05,10:1.08,11:1.02,12:0.92}[month]
    return 1.0

def budget_growth(year):
    return {2024:1.00, 2025:1.065, 2026:1.075}[year]

def scenarios(d):
    if d.year in (2024, 2025):
        return ["Budget","Actual"]
    return ["Budget","Actual"] if d.month <= 7 else ["Budget","Forecast"]

def pnl_group(code):
    return next(a["PnLGroup"] for a in ACCOUNTS if a["AccountCode"] == code)

def ytd(rows, scenario):
    sums = defaultdict(float)
    for r in rows:
        if r["Year"]==2026 and r["MonthNumber"]<=7 and r["Scenario"]==scenario:
            sums[pnl_group(r["AccountCode"])] += r["AmountEUR"]
    return sums

def kpis(s):
    return {
        "Revenue":s["Revenue"],
        "COGS":s["COGS"],
        "OPEX":s["OPEX"],
        "DA":s["D&A"],
        "EBITDA":s["Revenue"]+s["COGS"]+s["OPEX"]
    }

def main():
    rows, txid = [], 1
    for year in range(2024, 2027):
        for month in range(1, 13):
            d = date(year, month, 1)
            for scenario in scenarios(d):
                for bu in BUS:
                    for rg in REGIONS:
                        for acct in ACCOUNTS:
                            code = acct["AccountCode"]
                            value = BASE_AMOUNT[code] * bu["Weight"] * rg["Weight"] * ACCOUNT_BU_MULTIPLIER[code][bu["BusinessUnitKey"]]
                            value *= budget_growth(year) * seasonality(month, code)
                            value *= 1 + ((month-1) * (0.0015 if value > 0 else 0.0008))
                            if scenario == "Budget":
                                factor = 1.0 + random.uniform(-0.008,0.008)
                            elif year == 2024:
                                factor = 1.0 + random.uniform(-0.05,0.05)
                            elif year == 2025:
                                hist = {"Revenue":1.018,"COGS":1.012,"OPEX":1.022,"D&A":1.005}[acct["PnLGroup"]]
                                factor = hist + random.uniform(-0.025,0.025)
                            elif scenario == "Actual":
                                factor = ACTUAL_2026_FACTOR[code] + random.uniform(-0.012,0.012)
                            else:
                                factor = FORECAST_2026_FACTOR[code] + random.uniform(-0.008,0.008)
                            amount = round(value*factor,2)

                            volume, price = "", ""
                            if code in ("4000","4010"):
                                price_ref = 95 if code == "4000" else 62
                                volume = round(abs(amount)/price_ref,1)
                                price = round(price_ref*(1+random.uniform(-0.04,0.04)),2)

                            rows.append({
                                "TransactionID":f"FIN-{txid:06d}",
                                "DateKey":d.strftime("%Y%m%d"),"Date":d.isoformat(),"Year":year,
                                "MonthNumber":month,"Month":d.strftime("%b"),"Scenario":scenario,
                                "Company":COMPANY,"BusinessUnitKey":bu["BusinessUnitKey"],
                                "RegionKey":rg["RegionKey"],"CostCenterKey":CC_BY_ACCOUNT[code][bu["BusinessUnitKey"]],
                                "AccountCode":code,"AmountEUR":amount,"VolumeMWh":volume,"PriceEURPerMWh":price
                            })
                            txid += 1

    # Calibrate topline to +2.7% vs Budget.
    b = kpis(ytd(rows,"Budget"))
    a = kpis(ytd(rows,"Actual"))
    revenue_target = b["Revenue"]*1.027
    revenue_scale = revenue_target/a["Revenue"]
    for r in rows:
        if r["Year"]==2026 and r["MonthNumber"]<=7 and r["Scenario"]=="Actual" and pnl_group(r["AccountCode"])=="Revenue":
            r["AmountEUR"] = round(r["AmountEUR"]*revenue_scale,2)

    # Calibrate EBITDA to -11.3% vs Budget using selected cost drivers.
    b = kpis(ytd(rows,"Budget"))
    a = kpis(ytd(rows,"Actual"))
    target = b["EBITDA"]*(1-0.113)
    gap = target-a["EBITDA"]
    driver_codes = ["6010","6040","5010","6000","5000"]
    weights = {"6010":0.26,"6040":0.18,"5010":0.19,"6000":0.16,"5000":0.21}
    driver_abs = defaultdict(float)
    for r in rows:
        if r["Year"]==2026 and r["MonthNumber"]<=7 and r["Scenario"]=="Actual" and r["AccountCode"] in driver_codes:
            driver_abs[r["AccountCode"]] += abs(r["AmountEUR"])
    for code in driver_codes:
        factor = 1 - (gap*weights[code]/driver_abs[code])
        for r in rows:
            if r["Year"]==2026 and r["MonthNumber"]<=7 and r["Scenario"]=="Actual" and r["AccountCode"]==code:
                r["AmountEUR"] = round(r["AmountEUR"]*factor,2)

    fields = ['TransactionID', 'DateKey', 'Date', 'Year', 'MonthNumber', 'Month', 'Scenario', 'Company', 'BusinessUnitKey', 'RegionKey', 'CostCenterKey', 'AccountCode', 'AmountEUR', 'VolumeMWh', 'PriceEURPerMWh']
    write_csv(ROOT/"data/raw/fact_financials.csv", rows, fields)
    print(f"Generated {len(rows):,} rows.")

if __name__ == "__main__":
    main()

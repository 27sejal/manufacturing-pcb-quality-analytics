"""Calculate PCB quality KPIs and save charts from synthetic test data."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)
source = DATA / "pcb_test_results.csv"
if not source.exists():
    raise SystemExit("Missing data. Run: python scripts/generate_data.py")

df = pd.read_csv(source, parse_dates=["test_date"])
df = df.drop_duplicates(subset="test_id")
df = df.dropna(subset=["test_id", "production_line", "shift", "result"])
df = df[df.result.isin(["Pass", "Fail"])].copy()

total = len(df)
passed = int((df.result == "Pass").sum())
failed = int((df.result == "Fail").sum())
rework_count = int(df.rework_required.sum())
kpis = {
    "boards_tested": total,
    "passed": passed,
    "failed": failed,
    "first_pass_yield_percent": round(100 * passed / total, 2) if total else 0,
    "defect_rate_percent": round(100 * failed / total, 2) if total else 0,
    "rework_rate_percent": round(100 * rework_count / total, 2) if total else 0,
    "average_cycle_time_seconds": round(float(df.cycle_time_seconds.mean()), 2) if total else 0,
    "data_type": "synthetic demonstration data"
}
(OUT / "quality_kpis.json").write_text(json.dumps(kpis, indent=2))

def bar(series, title, xlabel, filename, horizontal=False):
    plt.figure(figsize=(9, 5))
    if horizontal:
        series.sort_values().plot(kind="barh")
    else:
        series.plot(kind="bar")
        plt.xticks(rotation=0)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Count / rate")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=160)
    plt.close()

defect_counts = df.loc[df.result == "Fail", "defect_type"].value_counts()
bar(defect_counts, "Failed boards by defect type (synthetic)", "Failed board count", "defects_by_type.png", True)
line_failure = df.assign(is_fail=(df.result == "Fail").astype(int)).groupby("production_line").is_fail.mean() * 100
bar(line_failure, "Failure rate by production line (synthetic)", "Production line", "failure_rate_by_line.png")
shift_failure = df.assign(is_fail=(df.result == "Fail").astype(int)).groupby("shift").is_fail.mean() * 100
bar(shift_failure, "Failure rate by shift (synthetic)", "Shift", "shift_performance.png")

print("Quality analysis complete:")
for key, value in kpis.items():
    print(f"  {key}: {value}")
print(f"Charts and KPI JSON saved to {OUT}")

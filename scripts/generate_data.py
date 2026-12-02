"""Generate synthetic PCB production test records (no real company data)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
rng = np.random.default_rng(17)

n = 5000
dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D")
lines = rng.choice(["SMT-01", "SMT-02", "SMT-03", "SMT-04"], n, p=[.28, .25, .27, .20])
shifts = rng.choice(["A", "B", "C"], n)
models = rng.choice(["Controller-A", "Controller-B", "Power-Module", "Sensor-Board"], n)
components = rng.choice(["Resistor", "Capacitor", "IC", "Connector", "Diode", "Solder Joint"], n)
# Slightly different probabilities create patterns worth investigating in the demo.
base_fail = np.where(lines == "SMT-03", .105, .065)
base_fail += np.where(shifts == "C", .025, 0)
failed = rng.random(n) < base_fail
defects = np.array(["None"] * n, dtype=object)
defect_types = ["Solder Bridge", "Open Circuit", "Wrong Component", "Insufficient Solder", "Functional Failure"]
defect_probs = [.30, .24, .18, .16, .12]
defects[failed] = rng.choice(defect_types, failed.sum(), p=defect_probs)
rework = failed & (rng.random(n) < .72)
cycle = np.clip(rng.normal(42, 8, n) + np.where(failed, 9, 0), 15, 100).round(1)

df = pd.DataFrame({
    "test_id": [f"T{i:06d}" for i in range(1, n + 1)],
    "test_date": dates.strftime("%Y-%m-%d"),
    "production_line": lines,
    "shift": shifts,
    "board_model": models,
    "component_area": components,
    "test_stage": "Initial",
    "result": np.where(failed, "Fail", "Pass"),
    "defect_type": defects,
    "rework_required": rework.astype(int),
    "cycle_time_seconds": cycle
})
df.to_csv(DATA / "pcb_test_results.csv", index=False)
print(f"Generated {len(df):,} synthetic PCB test records in {DATA}")

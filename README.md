<div align="center">

# 🏭 Manufacturing & PCB Quality Analytics
### An end-to-end production quality data analytics case study

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas)](https://pandas.pydata.org)
[![Quality](https://img.shields.io/badge/Focus-Manufacturing%20Quality-0F766E)](#)
[![Data](https://img.shields.io/badge/Dataset-Synthetic%20Demo-orange)](#data-disclaimer)

**Finding defect patterns, monitoring yield and supporting data-driven quality improvement.**

</div>

---

## 📌 Project overview

This project analyses a simulated PCB production test log. It demonstrates how a data analyst can turn inspection records into quality KPIs, identify recurring defect patterns, compare production lines and shifts, and communicate findings through charts and SQL.

The project is especially relevant to electronics manufacturing, production testing and quality analysis. All records are **synthetic** and do not represent any employer's production data.

## 🎯 Business questions

| Quality area | Business question |
|---|---|
| First-pass yield | What percentage of boards pass testing on the first attempt? |
| Defects | Which defect types occur most frequently? |
| Production line | Which line has the highest failure rate? |
| Shift analysis | Does the observed defect rate vary by shift? |
| Rework | How much production requires rework? |
| Test time | How does test cycle time vary by board model? |

## 🧰 Tech stack

**Python:** Pandas, NumPy, Matplotlib  
**SQL:** SQLite, GROUP BY, CASE, CTEs, joins, window functions  
**Quality concepts:** pass/fail, defect Pareto, first-pass yield, rework rate, line/shift comparison

## 🗂️ Repository structure

```text
manufacturing-pcb-quality-analytics/
├── data/                    # Generated synthetic test logs
├── outputs/                 # Charts and KPI summary
├── scripts/
│   ├── generate_data.py     # Reproducible PCB test data
│   └── analyze.py           # Quality KPIs and visualisations
├── sql/
│   └── quality_analysis.sql # Manufacturing SQL analysis
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Run locally

```bash
git clone https://github.com/27sejal/manufacturing-pcb-quality-analytics.git
cd manufacturing-pcb-quality-analytics

python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows: .venv\Scripts\activate

pip install -r requirements.txt
python scripts/generate_data.py
python scripts/analyze.py
```

The generated CSV is saved in `data/`; charts and KPI JSON are saved in `outputs/`.

## 📊 Quality KPIs

- Total boards tested
- Pass count and fail count
- First-pass yield (FPY)
- Defect rate
- Rework rate
- Defects by type, production line and shift
- Average test cycle time

**Definitions used**
- `FPY = first-attempt passing boards / total boards tested × 100`
- `Defect rate = failed boards / total boards tested × 100`
- `Rework rate = boards requiring rework / total boards tested × 100`

## 🔎 Analysis approach

1. Validate IDs, dates, categories and missing values.
2. Separate first-pass test outcomes from rework outcomes.
3. Calculate yield, defect and rework KPIs.
4. Rank defect types to create a Pareto-style view.
5. Compare results across lines, shifts and board models.
6. Translate patterns into questions for a quality investigation.

## 📈 Visual outputs

Run the analysis to create:
- `outputs/quality_kpis.json`
- `outputs/defects_by_type.png`
- `outputs/failure_rate_by_line.png`
- `outputs/shift_performance.png`

These visuals can be used as the basis for a Power BI quality dashboard.

## 🧠 SQL skills demonstrated

The SQL script includes overall yield calculations, defect Pareto ranking, line-level failure rates, shift comparisons, rework analysis and rolling/ranked defect summaries.

## 💡 Example improvement questions

- Should the most frequent defect type be prioritised for root-cause analysis?
- Does one line or shift show a consistently different failure rate?
- Are certain board models associated with longer test cycles?
- Is rework concentrated in a small number of defect categories?

These are investigation prompts, not conclusions. Validate any apparent pattern with process owners and real production evidence before recommending a corrective action.

## 🗺️ Next improvements

- Build a Power BI dashboard with slicers for date, line, shift and model.
- Add control charts and process capability analysis where suitable measurements exist.
- Track corrective and preventive actions (CAPA) over time.
- Add automated data-quality tests and a database connection.

## 📚 Data disclaimer

This repository uses programmatically generated sample data for demonstration and learning. It contains no proprietary records, actual PCB serial numbers, employee data or confidential manufacturing information.

---

<div align="center">

**Built as a Data Analyst portfolio case study**  
Python • SQL • Electronics Manufacturing • Quality Analytics

</div>

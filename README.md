# Analyze-customer-churn-Patterns

# Customer Churn Analytics Dashboard 📊

A complete customer churn analysis project built entirely in Python — no external dashboarding tools required. All 10 scripts are fully self-contained with data embedded inside, so you can run any of them instantly.

---

## 📁 Project structure

```
churn-analytics/
├── 01_kpi_summary.py          # KPI cards — total, churned, MRR lost, risk
├── 02_monthly_trend.py        # Monthly churn rate trend line
├── 03_churn_by_plan.py        # Churn rate by plan tier (Free → Enterprise)
├── 04_churn_reasons.py        # Top reasons customers churned
├── 05_cohort_analysis.py      # Churn by customer tenure cohort
├── 06_region_breakdown.py     # Churn rate across regions
├── 07_risk_scatter.py         # Risk score vs tenure scatter plot
├── 08_churn_by_contract.py    # Monthly vs Annual contract churn
├── 09_churn_by_seats.py       # Churn by number of seats/users
├── 10_churn_by_age.py         # Churn by customer age band
└── README.md
```

---

## 📊 Charts overview

| # | Script | Chart type | Key insight |
|---|---|---|---|
| 01 | `01_kpi_summary.py` | KPI cards | At-a-glance metrics |
| 02 | `02_monthly_trend.py` | Line chart | Churn acceleration over time |
| 03 | `03_churn_by_plan.py` | Bar chart | Free tier churns 14× more than Enterprise |
| 04 | `04_churn_reasons.py` | Horizontal bar | Price is the #1 exit reason |
| 05 | `05_cohort_analysis.py` | Bar chart | New customers (0–3 mo) at highest risk |
| 06 | `06_region_breakdown.py` | Horizontal bar | Regional churn variance |
| 07 | `07_risk_scatter.py` | Scatter plot | Risk vs tenure by plan & MRR |
| 08 | `08_churn_by_contract.py` | Grouped bar | Annual contracts retain better |
| 09 | `09_churn_by_seats.py` | Bar + scatter | Seat count vs churn & risk |
| 10 | `10_churn_by_age.py` | Bar + histogram | Age band churn distribution |

---

## 🚀 Getting started

### 1. Clone the repo
```bash
git clone https://github.com/your-username/churn-analytics.git
cd churn-analytics
```

### 2. Install dependencies
```bash
pip install pandas matplotlib numpy
```

### 3. Run any script
```bash
python3 01_kpi_summary.py
```

Each script saves a `.png` file in the same directory and opens a preview window.

> **No CSV files needed** — all 600 rows of data are embedded directly inside each script.

---

## 📦 Dataset

The embedded dataset contains **600 simulated customers** with **19 columns**:

| Column | Description |
|---|---|
| `CustomerID` | Unique identifier |
| `CompanyName` | Company name |
| `Plan` | Free · Starter · Pro · Enterprise |
| `MRR` | Monthly recurring revenue ($) |
| `Region` | North America · Europe · Asia Pacific · Latin America · Middle East |
| `Segment` | SMB · Mid-Market · Enterprise |
| `SignupDate` | Date customer signed up |
| `TenureMonths` | Months as a customer |
| `Status` | Active · Churned |
| `ChurnDate` | Date of churn (if applicable) |
| `ChurnReason` | Reason for churning |
| `LastLoginDate` | Most recent login date |
| `DaysSinceLogin` | Days since last login |
| `SupportTickets` | Number of support tickets raised |
| `NPS` | Net Promoter Score (-2 to 10) |
| `RiskScore` | Churn risk score (0–100) |
| `ContractType` | Monthly · Annual |
| `Seats` | Number of user seats |
| `CustomerAge` | Age of the customer contact (years) |

---

## 🛠️ Requirements

```
python >= 3.8
pandas
matplotlib
numpy
```

Install all at once:
```bash
pip install pandas matplotlib numpy
```

---

## 🌐 Hosting on GitHub Pages

This project outputs static `.png` charts. To showcase them:

1. Push to GitHub
2. Go to **Settings → Pages → Deploy from branch → main**
3. Add an `index.html` that embeds the PNGs to create a live gallery

---

## 📌 Notes

- All data is **simulated** for demonstration purposes
- Churn rates and risk scores are algorithmically generated to reflect realistic SaaS patterns
- Each script is fully independent — edit one without affecting the others

---

## 📄 License

MIT — free to use, modify, and distribute.

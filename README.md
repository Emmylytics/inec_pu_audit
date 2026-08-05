# 🗳️ INEC Polling Unit Audit

A Python-based data auditing tool developed to evaluate the completeness, accessibility, and consistency of polling unit records published on the Independent National Electoral Commission (INEC) Polling Unit Locator.

The project automates navigation through the electoral hierarchy **(State → Local Government Area → Ward)**, retrieves polling unit counts, identifies inaccessible wards, and generates structured audit reports for data validation and quality assessment.

---

## 🎯 Project Objective

This project was developed to independently audit the completeness, accessibility, and consistency of polling unit information available through the publicly accessible INEC Polling Unit Locator.

The audit process identifies inaccessible wards, loading inconsistencies, timeout events, and potential discrepancies between publicly published electoral statistics and records accessible through the live portal.

---

## ✨ Key Features

- Automated navigation through all States, LGAs and Wards
- Polling unit count extraction from the INEC Polling Unit Locator
- Detection of inaccessible or timed-out wards
- Identification of wards returning zero polling units
- State-level audit report generation
- Retry workflow for failed wards
- National report generation by merging state audit reports

---

## 📁 Project Structure

```
INEC_PU_Audit/
│
├── reports/
│   ├── states/
│   └── INEC_Nigeria_Audit.xlsx
│
├── src/
│   ├── auditor.py
│   ├── browser.py
│   ├── config.py
│   ├── main.py
│   ├── merge_reports.py
│   ├── navigator.py
│   └── retry_failed.py
│
├── .gitignore
├── README.md
└── requirements.txt

```

---

## 📄 Output

The project produces:

- Individual audit reports for each state
- A merged national audit report
- Retry reports for wards that could not be audited successfully

Each audit record contains:

- State
- Local Government Area (LGA)
- Ward
- Polling Unit Count
- Load Status
- Error Status
- Remarks

---

## 🛠️ Technology Stack

- Python
- Selenium
- Pandas
- OpenPyXL

---

## ⚠️ Disclaimer

This project is intended solely for research, data auditing, and quality assurance purposes using publicly available information from the INEC Polling Unit Locator. It is not affiliated with or endorsed by the Independent National Electoral Commission (INEC).

---

## 👤 Author

**Emmanuel Achugo**  
Data Analyst | Machine Learning & Predictive Analytics 

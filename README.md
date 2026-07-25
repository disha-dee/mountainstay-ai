# 🏔️ MountainStay AI

An end-to-end **Data Engineering** project that processes tourism and homestay booking data using the **Medallion Architecture (Bronze → Silver → Gold)** on **Databricks**, transforms data with **PySpark**, models it with **dbt**, and prepares analytics-ready datasets for dashboards.

---

# 🚀 Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming | Python, SQL |
| Data Processing | PySpark |
| Data Platform | Databricks |
| Storage | Delta Lake |
| Catalog | Unity Catalog |
| Transformation | dbt |
| Orchestration | Apache Airflow *(Coming Soon)* |
| Dashboard | Streamlit *(Coming Soon)* |
| Version Control | Git & GitHub |

---

# 🏗️ Architecture

```text
                   Raw Data
                      │
                      ▼
          Databricks Bronze Layer
                      │
                      ▼
          Databricks Silver Layer
                      │
                      ▼
           Databricks Gold Layer
                      │
                      ▼
             dbt Models & Tests
                      │
                      ▼
          Streamlit Analytics Dashboard
```

---

# 📂 Project Structure

```text
mountainstay-ai/
│
├── airflow/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── dbt/
│   └── mountainstay_dbt/
│       ├── models/
│       │   ├── bronze/
│       │   ├── silver/
│       │   └── gold/
│       ├── tests/
│       ├── macros/
│       ├── dbt_project.yml
│       └── README.md
│
├── docs/
│   └── images/
│
├── notebooks/
│   ├── 01_bronze_layer.ipynb
│   ├── 02_silver_layer.ipynb
│   └── 03_gold_layer.ipynb
│
├── src/
│
├── streamlit/
│
├── README.md
├── pyproject.toml
└── uv.lock
```

---

# 📊 Medallion Architecture

## 🥉 Bronze Layer

Raw datasets are ingested into Delta Tables.

Tables

- bookings
- weather_bronze

---

## 🥈 Silver Layer

Data cleaning, validation, standardization and feature engineering.

Tables

- silver_bookings
- silver_weather

---

## 🥇 Gold Layer

Business-ready analytical datasets.

Tables

- gold_area_performance
- gold_booking_source
- gold_homestay_performance
- gold_tourism_insights
- gold_weather

---

# 📈 dbt

Implemented using dbt Databricks.

Features

- Models
- Data Quality Tests
- Documentation
- Lineage Graph

Commands

```bash
dbt debug
dbt run
dbt test
dbt docs generate
dbt docs serve
```

---

# 📋 Data Quality Tests

Implemented using dbt.

✔ Unique Tests

✔ Not Null Tests

✔ Documentation

✔ Model Validation

---

# ⚡ Features

- End-to-End ETL Pipeline
- Medallion Architecture
- Delta Lake
- Unity Catalog
- PySpark Transformations
- dbt Modeling
- Data Quality Testing
- SQL Analytics
- Modular Data Pipeline

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/mountainstay-ai.git

cd mountainstay-ai
```

---

## Create Environment

```bash
uv sync
```

---

## Activate Environment

macOS / Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

---

## Run dbt

```bash
cd dbt/mountainstay_dbt

dbt debug

dbt run

dbt test

dbt docs generate

dbt docs serve
```

---

# 📷 Screenshots

## Databricks Workflow

*(Add Screenshot)*

---

## dbt Lineage Graph

*(Add Screenshot)*

---

## Gold Tables

*(Add Screenshot)*

---

## Streamlit Dashboard

*(Coming Soon)*

---

## Airflow DAG

*(Coming Soon)*

---

# 📌 Future Improvements

- Apache Airflow orchestration
- Streamlit dashboard
- Automated CI/CD with GitHub Actions
- Incremental dbt Models
- Data Freshness Tests
- Monitoring & Alerts

---

# 👩‍💻 Author

**Disha Chandra**

Data Engineer | Python | SQL | PySpark | Databricks | dbt

GitHub: https://github.com/disha-dee

LinkedIn: *(Add your LinkedIn URL)*

---

# ⭐ If you like this project

Give this repository a ⭐ on GitHub.
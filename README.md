# 🏔️ MountainStay AI

An AI-powered Data Engineering platform for homestay analytics built using Databricks, PySpark, dbt, Streamlit and Gemini AI.

## 📌 Overview

MountainStay AI helps homestay owners understand booking trends, tourism demand, customer behaviour and business performance through an interactive analytics dashboard and an AI assistant.

The project implements a modern Medallion Architecture (Bronze → Silver → Gold) and exposes business insights through Streamlit.

---

## 🚀 Features

- Bronze, Silver and Gold data pipelines
- PySpark ETL in Databricks
- Business KPI Dashboard
- Tourism Analytics
- Weather Insights
- Area Performance
- Booking Source Analytics
- AI Business Assistant powered by Gemini
- Docker Support
- dbt Models

---

## 🛠 Tech Stack

- Python
- PySpark
- Databricks
- SQL Warehouse
- Streamlit
- dbt
- Docker
- Gemini API
- Git

---

## 🏗 Architecture

```text
Booking Data
Weather Data
Tourism Data
        │
        ▼
 Bronze Layer
        │
        ▼
 Silver Layer
        │
        ▼
 Gold Layer
        │
        ▼
 Databricks SQL Warehouse
        │
        ▼
 Streamlit Dashboard
        │
        ▼
 Gemini AI Assistant
```

---

## 📊 Dashboard

### Executive Dashboard

> Add screenshot here

### Tourism Dashboard

> Add screenshot here

### AI Assistant

> Add screenshot here

---

## 📂 Project Structure

```text
src/
streamlit/
dbt/
docker/
data/
docs/
```

---

## ▶️ Run Locally

```bash
git clone https://github.com/disha-dee/mountainstay-ai

cd mountainstay-ai

uv sync

uv run streamlit run streamlit/app.py
```

---

## ⭐ Future Improvements

- Airflow orchestration
- CI/CD
- Unit testing
- Deployment
- Authentication

---

## 👩‍💻 Author

Disha Chandra
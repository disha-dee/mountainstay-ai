# 🏔️ MountainStay AI

An AI-powered analytics platform for homestay businesses built using Databricks, PySpark, Streamlit, and Gemini AI.

MountainStay AI transforms raw booking data into business insights through a modern Medallion Architecture (Bronze → Silver → Gold) and provides an interactive dashboard for owners to monitor performance, tourism trends, weather, and business health.

---

## ✨ Features

- 📊 Interactive Streamlit Dashboard
- ⚡ PySpark ETL Pipeline
- 🥉 Bronze → 🥈 Silver → 🥇 Gold Data Architecture
- 🤖 AI Assistant powered by Gemini
- 📈 Business Performance Analytics
- 🌦️ Weather & Tourism Insights
- 🏡 Homestay Performance Tracking
- 📍 Area-wise Analytics
- 💰 Revenue & Booking Source Analysis

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Data Processing | PySpark |
| Data Platform | Databricks |
| Storage | Delta Lake |
| Database | SQL |
| Dashboard | Streamlit |
| AI | Gemini API |
| Version Control | Git & GitHub |

---

## 🏗️ Architecture

```
Raw Data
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
Streamlit Dashboard
    │
    ▼
Gemini AI Assistant
```

---

## 📸 Dashboard Preview

### Home

![Home](docs/screenshots/home.png)

### Tourism Dashboard

![Tourism](docs/screenshots/tourism.png)

### Homestays

![Homestays](docs/screenshots/homestays.png)

### Weather Insights

![Weather](docs/screenshots/weather.png)

### Area Performance

![Area](docs/screenshots/area.png)

### Booking Source Analysis

![Booking Source](docs/screenshots/booking_source.png)

### Business Health

![Business Health](docs/screenshots/health.png)

### AI Assistant

![AI Assistant](docs/screenshots/assistant.png)

---

## 📂 Project Structure

```text
mountainstay-ai/
├── data/
├── docs/
│   └── screenshots/
├── streamlit/
├── src/
├── notebooks/
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/your-username/mountainstay-ai.git
cd mountainstay-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run streamlit/app.py
```

---

## 🔮 Future Enhancements

- User authentication
- Live weather integration
- Real-time booking ingestion
- Automated alerts
- Booking demand forecasting
- Cloud deployment

---

## 👩‍💻 Author

**Disha Chandra**

If you found this project interesting, feel free to ⭐ the repository.
# 🧳 Luggage Competitive Intelligence Dashboard

## 🚀 Overview

This project is an end-to-end **Competitive Intelligence Dashboard** built to analyze luggage brands on Amazon India.
It transforms raw marketplace data into **actionable insights** using web scraping, sentiment analysis, and interactive visualization.

The goal is to help decision-makers understand:

* Which brands offer premium vs value positioning
* Customer sentiment trends
* Pricing and discount strategies
* Value-for-money insights

---

## 🧠 Key Features

### 🔍 Data Collection

* Automated product scraping using Playwright
* Extracted:

  * Brand, Product Name
  * Price, Rating, Review Count

### 💬 Sentiment Analysis

* Review-based sentiment scoring using NLP
* Positive & negative signal extraction
* Default sentiment handling for missing data

### 📊 Competitive Analysis

* Brand-wise comparison across:

  * Average Price
  * Average Rating
  * Sentiment Score
  * Discount %
* Value-for-Money Score:

  Value Score = (Sentiment × Rating) / Price

---

### 🎯 Interactive Dashboard

Built using Streamlit with:

* Dynamic charts (Plotly)
* Brand comparison views
* Price vs Rating analysis
* Filters & drilldowns
* AI-generated insights

---

### 🤖 Agent Insights

Automatically highlights:

* Best performing brand (sentiment)
* Most affordable brand
* Best value-for-money brand
* Potential anomalies in data

---

## ⚙️ Tech Stack

* **Backend:** Python
* **Scraping:** Playwright
* **Data Processing:** Pandas
* **Visualization:** Plotly
* **Frontend:** Streamlit
* **NLP:** TextBlob

---

## 📁 Project Structure

```
luggage-dashboard/
│
├── data/
│   ├── raw/
│   ├── processed/
│
├── scraper/
│   └── scraper.py
│
├── analysis/
│   ├── sentiment.py
│   ├── process.py
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
├── README.md
```

---

## 🔄 Data Pipeline

```
Scraping → Raw Data → Cleaning → Sentiment Analysis → Aggregation → Dashboard
```

---

## ▶️ How to Run Locally

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Run pipeline

```
python scraper/scraper.py
python analysis/sentiment.py
python analysis/process.py
```

### 3️⃣ Run dashboard

```
streamlit run dashboard/app.py
```

---

## 🌐 Deployment

The application is deployed using Streamlit Community Cloud.

### Steps:

1. Push project to GitHub
2. Connect repository to Streamlit Cloud
3. Select:

   ```
   dashboard/app.py
   ```
4. Deploy

---

## ⚠️ Important Note

Due to Amazon’s anti-scraping mechanisms:

* Product data is scraped using Playwright
* Review data is partially simulated for stability

This ensures:

* Reliable execution
* Consistent dataset for analysis

---

## 📈 Insights Example

* Brands with higher pricing do not always yield higher sentiment
* Certain brands rely heavily on discounting strategies
* Value-for-money analysis reveals hidden winners

---

## 🚀 Future Improvements

* Real-time data pipeline automation
* Aspect-based sentiment analysis
* LLM-powered insight generation
* Review authenticity detection
* Advanced filtering & segmentation

---

## 👨‍💻 Author

**Alok Tiwari**
BTech CSE | Data Science & Web Development Enthusiast

---

## ⭐ Final Note

This project goes beyond static reporting by combining:

* Data engineering
* Machine learning
* Product thinking
* UI/UX design

to deliver a **decision-ready intelligence system**.

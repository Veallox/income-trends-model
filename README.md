# Emerging Income Trends & Job Visualizer (2026)

This project is a **Machine Learning-powered dashboard** that identifies and visualizes emerging ways people are making money and new job trends in 2025-2026. It uses real-time data and advanced NLP to categorize job opportunities into modern trends like the Gig Economy, Emerging Tech, and Sustainability.

## 🚀 Features
- **Real-Time Data Fetching**: Integrates with job market APIs (like Adzuna) to get the latest listings.
- **ML Trend Analysis**: Uses a Zero-Shot Classification model (`facebook/bart-large-mnli`) to categorize jobs without prior training on specific labels.
- **Interactive Visualizations**: Dynamic charts showing salary distributions and trend prevalence.
- **Direct Job Links**: Provides actionable links to real-world job opportunities.

## 🛠️ Blueprint & Architecture
1. **Data Layer**: `data_fetcher.py` handles API requests and data normalization.
2. **ML Layer**: `model.py` utilizes Hugging Face Transformers to perform semantic analysis on job descriptions.
3. **UI Layer**: `app.py` built with Streamlit for a responsive, interactive user experience.
4. **Deployment**: Designed for Hugging Face Spaces (Streamlit SDK).

## 📖 How to Use
1. **Search**: Enter a keyword (e.g., "AI", "Remote", "Sustainability") in the sidebar.
2. **Analyze**: Click "Fetch and Analyze Real-Time Data".
3. **Explore**: View the trend distribution pie chart and salary bar charts.
4. **Apply**: Expand job listings to see details and click the link to view the original posting.

## 💻 Local Setup
```bash
git clone https://github.com/Veallox/income-trends-model.git
cd income-trends-model
pip install -r requirements.txt
streamlit run app.py
```

## 🌐 Deployment on Hugging Face
1. Create a new Space on Hugging Face.
2. Select **Streamlit** as the SDK.
3. Upload `app.py`, `model.py`, `data_fetcher.py`, and `requirements.txt`.
4. The Space will automatically build and host your model.

---
*Note: This project was developed as a blueprint for real-time job market analysis.*

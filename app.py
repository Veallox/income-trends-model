import streamlit as st
import pandas as pd
import plotly.express as px
from data_fetcher import JobDataFetcher
from model import TrendAnalyzer

st.set_page_config(page_title="Emerging Income Trends 2026", layout="wide")

st.title("🚀 Emerging Income Trends & Job Visualizer")
st.markdown("""
This application uses **Machine Learning** to analyze real-time job market data and identify new ways people are making money in 2025-2026.
Data is fetched from real-time job feeds and analyzed using a **Zero-Shot Classification** model.
""")

# Sidebar for controls
st.sidebar.header("Settings")
keyword = st.sidebar.text_input("Search Keyword", "Remote")
results_count = st.sidebar.slider("Number of Results", 5, 50, 10)

@st.cache_resource
def load_analyzer():
    return TrendAnalyzer()

@st.cache_data
def fetch_and_analyze(keyword, count):
    fetcher = JobDataFetcher()
    data = fetcher.fetch_real_time_data(keyword=keyword, results_per_page=count)
    analyzer = load_analyzer()
    return analyzer.analyze_trends(data)

if st.sidebar.button("Fetch and Analyze Real-Time Data"):
    with st.spinner("Fetching data and running ML model..."):
        df = fetch_and_analyze(keyword, results_count)
        
        if not df.empty:
            # Metrics
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Jobs Analyzed", len(df))
            col2.metric("Top Trend", df["trend_category"].mode()[0])
            col3.metric("Avg Salary (Min)", f"${df["salary_min"].mean():,.0f}")

            # Visualizations
            st.subheader("📊 Trend Distribution")
            fig_pie = px.pie(df, names=\'trend_category\', title=\'Distribution of Emerging Job Categories\', hole=0.3)
            st.plotly_chart(fig_pie, use_container_width=True)

            st.subheader("💰 Salary by Trend Category")
            fig_bar = px.bar(df, x=\'trend_category\', y=\'salary_min\', color=\'trend_category\', 
                             title=\'Minimum Salary by Trend\', hover_data=["title", "company"])
            st.plotly_chart(fig_bar, use_container_width=True)

            # Job Listings with Links
            st.subheader("🔗 Real-Time Job Opportunities")
            for idx, row in df.iterrows():
                with st.expander(f"{row[\'title\']} at {row[\'company\']} ({row[\'trend_category\']})"):
                    st.write(f"**Location:** {row[\'location\']}")
                    st.write(f"**Salary (Min):** ${row[\'salary_min\']:,}")
                    st.write(f"**Description:** {row[\'description\']}")
                    st.markdown(f"[View Job Listing]({row[\'link\']})")
        else:
            st.error("No data found for the given keyword.")

st.sidebar.markdown("---")
st.sidebar.info("Built with Hugging Face Transformers & Streamlit.")

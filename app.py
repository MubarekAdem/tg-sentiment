import streamlit as st
import pandas as pd
from src.parser import aggregate_files
from src.cleaner import process_dataframe
from src.analysis import compute_sentiment, get_activity_fig, get_top_words_fig

st.set_page_config(page_title="Telegram Analysis", layout="wide")
st.title("📊 Telegram Sentiment Dashboard")

# 1. Sidebar Data Loading
if st.sidebar.button("🔄 Refresh & Process Data"):
    raw_df = aggregate_files('data/raw/')
    clean_df = process_dataframe(raw_df)
    final_df = compute_sentiment(clean_df)
    final_df.to_csv('data/processed/final_data.csv', index=False)
    st.sidebar.success("Done!")

# 2. Load and Display
try:
    df = pd.read_csv('data/processed/final_data.csv')
    df['datetime'] = pd.to_datetime(df['datetime'])

    # Row 1: Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Messages", len(df))
    c2.metric("Sentiment Score", round(df['sentiment_score'].mean(), 2))
    
    # Row 2: Charts
    st.plotly_chart(get_activity_fig(df), use_container_width=True)
    
    col_left, col_right = st.columns(2)
    with col_left:
        st.plotly_chart(get_top_words_fig(df), use_container_width=True)
    with col_right:
        # Simple sentiment pie chart
        sentiment_counts = df['sentiment_label'].value_counts()
        st.write("### Sentiment Distribution")
        st.bar_chart(sentiment_counts)

except FileNotFoundError:
    st.info("Click 'Refresh Data' in the sidebar to start.")
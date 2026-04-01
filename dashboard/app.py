import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide")

# 📥 Load Data
df = pd.read_csv("data/processed/final_data.csv")
summary = pd.read_csv("data/processed/brand_summary.csv")

# 🎨 Styling (WOW UI)
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0F172A, #1E293B);
    color: white;
}
.metric-card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# 🚀 TITLE
st.title("🧳 Luggage Intelligence Dashboard")

# 🔥 METRICS (UPGRADED)
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Brands", len(summary))
col2.metric("Avg Price", f"₹{int(summary['price'].mean())}")
col3.metric("Avg Rating", round(summary["rating"].mean(), 2))
col4.metric("Avg Sentiment", round(summary["sentiment"].mean(), 2))

# 💎 VALUE SCORE CHART
st.subheader("💎 Value for Money Analysis")

fig_val = px.bar(
    summary,
    x="brand",
    y="value_score",
    color="value_score",
    title="Value Score by Brand",
    color_continuous_scale="viridis"
)

st.plotly_chart(fig_val, use_container_width=True)

# 📊 SENTIMENT COMPARISON
st.subheader("📊 Sentiment Comparison")

fig_sent = px.bar(
    summary,
    x="brand",
    y="sentiment",
    color="sentiment",
    title="Sentiment by Brand"
)

st.plotly_chart(fig_sent, use_container_width=True)

# 💰 PRICE VS RATING
st.subheader("💰 Price vs Rating")

fig_scatter = px.scatter(
    summary,
    x="price",
    y="rating",
    size="review_count",
    color="brand",
    hover_name="brand",
    title="Price vs Rating Analysis"
)

st.plotly_chart(fig_scatter, use_container_width=True)

# 📋 CLEAN TABLE
st.subheader("📋 Comparison Table")

st.dataframe(summary.sort_values("value_score", ascending=False))

# 🤖 SMART AGENT INSIGHTS
st.subheader("🤖 AI Insights")

best_sent = summary.sort_values("sentiment", ascending=False).iloc[0]
best_value = summary.sort_values("value_score", ascending=False).iloc[0]
cheap = summary.sort_values("price").iloc[0]

st.success(f"🏆 {best_sent['brand']} wins in customer satisfaction.")
st.info(f"💎 {best_value['brand']} offers best value for money.")
st.warning(f"💰 {cheap['brand']} is the most affordable brand.")

# 🚨 ANOMALY INSIGHT
low_sent_high_rating = summary[
    (summary["rating"] > 4) & (summary["sentiment"] < 0.2)
]

if not low_sent_high_rating.empty:
    brand = low_sent_high_rating.iloc[0]["brand"]
    st.error(f"⚠️ {brand} has high ratings but poor sentiment (possible inconsistency).")

# 🔍 FILTERS
st.sidebar.title("🔍 Filters")

selected_brand = st.sidebar.multiselect(
    "Select Brand", df["brand"].unique(), default=df["brand"].unique()
)

filtered_df = df[df["brand"].isin(selected_brand)]

st.subheader("📦 Filtered Product Data")
st.dataframe(filtered_df)
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Mutual Fund Analytics", layout="wide")
st.title("Mutual Fund Analytics")

m = pd.read_csv("data/processed/fund_metrics.csv")

cat = st.sidebar.multiselect("Category", m["category"].unique(), default=list(m["category"].unique()))
sub = st.sidebar.multiselect("Sub-category", m["sub_category"].unique(), default=list(m["sub_category"].unique()))
f = m[m["category"].isin(cat) & m["sub_category"].isin(sub)]

c1, c2, c3 = st.columns(3)
c1.metric("Funds", len(f))
c2.metric("Avg CAGR", f"{f['cagr'].mean():.1%}")
c3.metric("Avg Volatility", f"{f['volatility'].mean():.1%}")

st.subheader("Risk vs Return")
st.plotly_chart(px.scatter(f, x="volatility", y="cagr", color="sub_category",
                           hover_data=["fund_house"]), use_container_width=True)

st.subheader("Top 10 by Sharpe")
st.dataframe(f.sort_values("sharpe", ascending=False).head(10))
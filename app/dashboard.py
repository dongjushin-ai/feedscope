import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))

import streamlit as st
import pandas as pd
import plotly.express as px

from database import init_db
from metrics import load_posts, summarize


st.set_page_config(
    page_title="FeedScope",
    layout="wide"
)

init_db()

st.title("FeedScope: Political Feed Bias Monitor")

df = load_posts()
summary = summarize(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Posts", summary["total_posts"])
col2.metric("Bias Score", round(summary["bias_score"], 3))
col3.metric("Extremity Score", round(summary["extremity_score"], 3))
col4.metric("Aggression Score", round(summary["aggression_score"], 3))

st.divider()

if df.empty:
    st.warning("아직 수집된 게시물이 없습니다. 먼저 collector.py를 실행하세요.")
else:
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")

    st.subheader("Orientation Distribution")
    orientation_counts = df["orientation"].value_counts().reset_index()
    orientation_counts.columns = ["orientation", "count"]

    fig1 = px.bar(
        orientation_counts,
        x="orientation",
        y="count",
        title="Political Orientation Count"
    )
    st.plotly_chart(fig1, width="stretch")

    st.subheader("Bias Score Over Time")

    time_df = df.dropna(subset=["created_at"]).copy()
    time_df = time_df.sort_values("created_at")
    time_df["rolling_bias"] = time_df["orientation_score"].rolling(window=10, min_periods=1).mean()

    fig2 = px.line(
        time_df,
        x="created_at",
        y="rolling_bias",
        title="Rolling Bias Score"
    )
    st.plotly_chart(fig2, width="stretch")

    st.subheader("Extremity by Keyword")

    keyword_df = df.groupby("keyword", as_index=False)["extremity_score"].mean()

    fig3 = px.bar(
        keyword_df,
        x="keyword",
        y="extremity_score",
        title="Average Extremity Score by Keyword"
    )
    st.plotly_chart(fig3, width="stretch")

    st.subheader("Recent Posts")

    show_cols = [
        "created_at",
        "keyword",
        "author",
        "orientation",
        "orientation_score",
        "aggression_score",
        "extremity_score",
        "content",
        "url"
    ]

    
    st.dataframe(
    df[show_cols],
    width="stretch"
    )
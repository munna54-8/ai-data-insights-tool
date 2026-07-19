import streamlit as st
import pandas as pd
import json
import sys
sys.path.append("scripts")
from profiler import profile_dataframe
from narrator import generate_insights

st.set_page_config(page_title="AI Data Insights Tool", page_icon="📊", layout="wide")

st.title("📊 AI-Powered Data Insights Tool")
st.caption("Upload any messy CSV. Get an automated data-quality profile and a plain-English summary, powered by Gemini.")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Preview")
    st.dataframe(df.head(10))

    with st.spinner("Profiling your data..."):
        profile = profile_dataframe(df)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", profile["shape"]["rows"])
    col2.metric("Columns", profile["shape"]["columns"])
    col3.metric("Duplicate rows", profile["duplicate_rows"])
    col4.metric("Missing cells", profile["total_missing_cells"])

    st.subheader("Column details")
    st.dataframe(pd.DataFrame(profile["columns"]))

    st.subheader("🤖 AI-Generated Insights")
    with st.spinner("Generating insights with Gemini..."):
        sample = df.head(10).to_string()
        insights = generate_insights(profile, sample)
    st.write(insights)
else:
    st.info("Upload a CSV to get started. Try one of your own messy datasets!")
# AI-Powered Data Insights Tool

## Problem
Every data analyst spends time doing the same first steps on any new dataset: checking for missing values, spotting duplicate/inconsistent categories, and figuring out what the data is even about. This tool automates that first pass — upload any CSV, get an instant data-quality profile and a plain-English AI-generated summary.

## Live demo
**https://ai-data-insights-tool-tzc8ffh22evzdbyoxyzvjn.streamlit.app/**

## Approach
- Pandas-based profiling engine: detects duplicate rows, missing values per column, unique-value counts (which surfaces silent issues like "Delhi" vs "delhi" being counted as different categories)
- Gemini API generates a plain-English summary of what the dataset appears to be about, real data-quality issues found, and questions worth investigating further
- Streamlit for the interactive web interface, deployed live on Streamlit Community Cloud

## Key design decisions
- Built to work on *any* uploaded CSV, not a fixed dataset — this is a reusable tool, not a one-off analysis
- The AI narrative layer is grounded in the actual computed profile (passed as structured context), not just asked to guess about the data blind
- API key is stored as a Streamlit Cloud secret, never committed to the public repo

## Tools
Python, Pandas, Streamlit, Google Gemini API

## Try it yourself
Upload any messy CSV — including raw (uncleaned) files from earlier projects in this portfolio — and watch it profile and explain the data automatically.
import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image
import os

# --- PAGE SETUP ---
st.set_page_config(page_title="🎓 Student Performance Dashboard", layout="wide")
st.title("🎓 Student Performance Dashboard")

# --- LOAD IMAGE (optional logo) ---
logo_path = r"C:\Users\DELL M\Desktop\projects\streamlit\logo.png"
if os.path.exists(logo_path):
    image = Image.open(logo_path)
    st.image(image, width=120) 
else:
    st.warning("⚠️ No logo image found (logo.jppngg). You can add one later.")

# --- LOAD EXCEL FILE ---
excel_file = r"C:\Users\DELL M\Desktop\projects\streamlit\student_scores.xlsx"
sheet_name = "degrees"

if not os.path.exists(excel_file):
    st.error(f" File not found: {excel_file}")
else:
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    st.subheader(" Students Data")
    st.dataframe(df)

    # --- CALCULATE AVERAGE PER SUBJECT ---
    avg_subjects = df[['Science', 'Math', 'History']].mean().reset_index()
    avg_subjects.columns = ['Subject', 'Average Score']

    # --- PIE CHART ---
    st.subheader(" Average Scores by Subject")
    pie_chart = px.pie(
        avg_subjects,
        names='Subject',
        values='Average Score',
        title='Average Scores by Subject',
        color_discrete_sequence=px.colors.sequential.RdBu
    )
    st.plotly_chart(pie_chart, use_container_width=True)

    # --- FILTERING ---
    st.sidebar.header("🔍 Filters")
    subject = st.sidebar.selectbox("Select Subject", ['Science', 'Math', 'History'])
    min_score = st.sidebar.slider("Minimum Score", 0, 100, 70)

    filtered_df = df[df[subject] >= min_score]
    st.subheader(f"Students with {subject} ≥ {min_score}")
    st.dataframe(filtered_df)

    # --- BAR CHART ---
    st.subheader(f"{subject} Scores")
    bar_chart = px.bar(
        filtered_df,
        x='Name',
        y=subject,
        color=subject,
        title=f"{subject} Scores (≥ {min_score})",
        text_auto=True,
        height=500
    )
    st.plotly_chart(bar_chart, use_container_width=True)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Settings
st.set_page_config(
    page_title="Student Performance Analytics Dashboard",
    layout="wide"
)

# Title
st.title(" Student Performance Analytics Dashboard")
# Load Dataset
df = pd.read_csv("student_performance_data.csv")
# Sidebar
st.sidebar.header("Filters")

gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + list(df["gender"].unique())
)

if gender != "All":
    df = df[df["gender"] == gender]

# KPI Cards
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Avg Study Hours", round(df["study_hours_per_day"].mean(), 1))
col3.metric("Avg Attendance %", round(df["attendance_percentage"].mean(), 1))
col4.metric("Avg Overall Score", round(df["overall_score"].mean(), 1))

st.divider()

# Dataset Preview
st.subheader("Dataset Preview")
st.dataframe(df)

st.divider()

# Average Scores Chart
st.subheader("Average Academic Performance")

avg_data = {
    "Assignment": df["assignment_score"].mean(),
    "Midterm": df["midterm_score"].mean(),
    "Final Exam": df["final_exam_score"].mean(),
    "Participation": df["participation_score"].mean()
}

fig1, ax1 = plt.subplots()

ax1.bar(avg_data.keys(), avg_data.values())

ax1.set_ylabel("Average Score")
ax1.set_title("Average Scores Comparison")

st.pyplot(fig1)

st.divider()

# Grade Distribution
st.subheader("Grade Distribution")

grade_counts = df["grade"].value_counts()

fig2, ax2 = plt.subplots()

ax2.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%"
)

ax2.set_title("Grade Distribution")

st.pyplot(fig2)

st.divider()

# Study Hours vs Overall Score
st.subheader("Study Hours vs Overall Score")

st.scatter_chart(
    df,
    x="study_hours_per_day",
    y="overall_score"
)

st.divider()

# Attendance vs Overall Score
st.subheader("Attendance vs Overall Score")

st.scatter_chart(
    df,
    x="attendance_percentage",
    y="overall_score"
)

st.divider()

# Summary Statistics
st.subheader("Summary Statistics")

st.write(df.describe())

st.success("Dashboard Loaded Successfully!")

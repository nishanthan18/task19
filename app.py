import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Student Dashboard", layout="wide")

# Title
st.title("📊 Student Performance Dashboard")

# Load data
df = pd.read_csv("student_data.csv")

# Sidebar filters
st.sidebar.header("🔍 Filters")

dept = st.sidebar.multiselect(
    "Select Department",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

min_marks = st.sidebar.slider(
    "Minimum Marks",
    int(df["Marks"].min()),
    int(df["Marks"].max()),
    60
)

# Filtered data
filtered_df = df[(df["Department"].isin(dept)) & (df["Marks"] >= min_marks)]

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(filtered_df))
col2.metric("Average Marks", round(filtered_df["Marks"].mean(), 2))
col3.metric("Max Marks", filtered_df["Marks"].max())

# Show dataset
st.subheader("📋 Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Chart section
st.subheader("📈 Visualizations")

chart_col1, chart_col2 = st.columns(2)

# Bar Chart
with chart_col1:
    st.write("### Marks by Student")
    fig, ax = plt.subplots()
    ax.bar(filtered_df["Name"], filtered_df["Marks"])
    ax.tick_params(axis='x', rotation=90)
    st.pyplot(fig)

# Histogram
with chart_col2:
    st.write("### Marks Distribution")
    fig, ax = plt.subplots()
    ax.hist(filtered_df["Marks"], bins=10)
    st.pyplot(fig)

# Pie Chart
st.subheader("🥧 Department Distribution")
dept_counts = filtered_df["Department"].value_counts()

fig, ax = plt.subplots()
ax.pie(dept_counts, labels=dept_counts.index, autopct='%1.1f%%')
st.pyplot(fig)

# Line Chart
st.subheader("📉 Marks Trend")
fig, ax = plt.subplots()
ax.plot(filtered_df["Marks"].values)
st.pyplot(fig)
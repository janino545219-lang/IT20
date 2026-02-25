import streamlit as st
import pandas as pd
import plotly.express as px

# Set page configuration
st.set_page_config(page_title="Student Performance UI", layout="wide")

# Title and Description
st.title("📊 Student Performance Analytics Dashboard")
st.markdown("This dashboard analyzes student test scores based on demographics and preparation.")

# --- LOAD DATA ---
@st.cache_data
def load_data():
    # Make sure 'StudentsPerformance.csv' is in the same folder as this script
    df = pd.read_csv("StudentsPerformance.csv")
    # Calculate an Average Score for convenience
    df['Average Score'] = df[['math score', 'reading score', 'writing score']].mean(axis=1)
    return df

try:
    df = load_data()

    # --- SIDEBAR FILTERS ---
    st.sidebar.header("Filter Options")
    
    gender = st.sidebar.multiselect(
        "Select Gender:",
        options=df["gender"].unique(),
        default=df["gender"].unique()
    )

    ethnicity = st.sidebar.multiselect(
        "Select Race/Ethnicity:",
        options=df["race/ethnicity"].unique(),
        default=df["race/ethnicity"].unique()
    )

    education = st.sidebar.multiselect(
        "Parental Education:",
        options=df["parental level of education"].unique(),
        default=df["parental level of education"].unique()
    )

    # Apply filters
    mask = (df["gender"].isin(gender)) & \
           (df["race/ethnicity"].isin(ethnicity)) & \
           (df["parental level of education"].isin(education))
    df_filtered = df[mask]

    # --- MAIN KPI METRICS ---
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Students", len(df_filtered))
    with col2:
        st.metric("Avg Math Score", round(df_filtered["math score"].mean(), 1))
    with col3:
        st.metric("Avg Reading Score", round(df_filtered["reading score"].mean(), 1))
    with col4:
        st.metric("Avg Writing Score", round(df_filtered["writing score"].mean(), 1))

    st.divider()

    # --- VISUALIZATIONS ---
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("Scores by Ethnicity & Gender")
        fig_bar = px.bar(
            df_filtered, 
            x="race/ethnicity", 
            y="math score", 
            color="gender", 
            barmode="group",
            color_discrete_sequence=["#FF4B4B", "#1C83E1"]
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with chart_col2:
        st.subheader("Impact of Test Prep Course")
        fig_box = px.box(
            df_filtered, 
            x="test preparation course", 
            y="Average Score", 
            points="all",
            color="test preparation course"
        )
        st.plotly_chart(fig_box, use_container_width=True)

    # --- SCATTER PLOT ---
    st.subheader("Reading vs. Writing Correlation")
    fig_scatter = px.scatter(
        df_filtered, 
        x="reading score", 
        y="writing score", 
        color="parental level of education",
        size="math score",
        hover_data=['gender']
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    # --- DATA TABLE ---
    with st.expander("🔎 View Raw Filtered Data"):
        st.dataframe(df_filtered, use_container_width=True)

except FileNotFoundError:
    st.error("Error: 'StudentsPerformance.csv' not found. Please make sure the CSV file is in the same folder as this script.")
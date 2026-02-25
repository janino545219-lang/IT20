import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

st.set_page_config(page_title="Student Predictor UI")

# Load the "Brain" we created in train_model.py
with open('student_model.pkl', 'rb') as f:
    data = pickle.load(f)
    model = data['model']
    encoders = data['encoders']

st.title("🎓 Student Score Predictor")

# Sidebar for Inputs
st.sidebar.header("Student Information")
gender = st.sidebar.selectbox("Gender", encoders['gender'].classes_)
race = st.sidebar.selectbox("Ethnicity", encoders['race/ethnicity'].classes_)
edu = st.sidebar.selectbox("Parental Education", encoders['parental level of education'].classes_)
lunch = st.sidebar.selectbox("Lunch Type", encoders['lunch'].classes_)
prep = st.sidebar.selectbox("Test Prep Course", encoders['test preparation course'].classes_)

# Convert inputs to numbers using the saved encoders
input_data = pd.DataFrame([[
    encoders['gender'].transform([gender])[0],
    encoders['race/ethnicity'].transform([race])[0],
    encoders['parental level of education'].transform([edu])[0],
    encoders['lunch'].transform([lunch])[0],
    encoders['test preparation course'].transform([prep])[0]
]], columns=['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course'])

# Predict!
prediction = model.predict(input_data)

# UI Display
col1, col2 = st.columns(2)

with col1:
    st.subheader("Predicted Result")
    st.write(f"Based on the background provided, the estimated Average Score is:")
    st.title(f"{prediction[0]:.2f}%")

with col2:
    # Small Visual from your dataset
    df_raw = pd.read_csv('StudentsPerformance.csv')
    fig = px.histogram(df_raw, x="math score", color="gender", title="Score Distribution")
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Raw Dataset Preview")
st.dataframe(df_raw.head(10))
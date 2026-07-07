
import streamlit as st
from components.ui import hero

def show():
    hero("About Project", "Customer Intelligence and Analytics Platform delivered alongside Week 1.")
    st.markdown("""
    <div class="content-card">
    <h3>Project Description</h3>
    <p>
    This project helps participants build a complete customer analytics platform using Pandas, NumPy, Plotly, and Streamlit.
    It includes data cleaning, exploratory analysis, feature engineering, insight generation, and interactive dashboard deployment.
    </p>

    <h3>Skills Practiced</h3>
    <ul>
        <li>Data collection and loading</li>
        <li>Data cleaning with Pandas</li>
        <li>Numerical operations with NumPy</li>
        <li>Feature engineering</li>
        <li>Exploratory data analysis</li>
        <li>Interactive visualization with Plotly</li>
        <li>Dashboard deployment with Streamlit</li>
    </ul>

    <h3>Business Use Case</h3>
    <p>
    The dashboard enables businesses to understand customers, revenue trends, product performance, geography-based sales, and actionable insights.
    </p>
    </div>
    """, unsafe_allow_html=True)

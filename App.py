import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOGO = BASE_DIR / "mealmint-logo.png"

# =====================================================
# PAGE CONFIGURATION
# =====================================================
st.set_page_config(
    page_title="MealMint | Food Meets Finance",
    page_icon=str(LOGO) if LOGO.exists() else "🥑",
    layout="wide",
    initial_sidebar_state="expanded"
)
DB = "mealmint.db"

# =====================================================
# BRANDING & CUSTOM CSS
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: #F5F8F5;
    color: #173C36;
}
section[data-testid="stSidebar"] {
    background: #E3F6EE;
}
h1, h2, h3 {
    font-family: 'Manrope', sans-serif;
    color: #0E7A5C;
}
.stButton > button {
    background: #0E9F78;
    color: #FFFFFF;
    border: none;
    border-radius: 10px;
}
.stButton > button:hover {
    background: #0B8566;
    color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

# Logo at the top of the sidebar
if LOGO.exists():
    st.sidebar.image(str(LOGO), width=90)

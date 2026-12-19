
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MealMint | Food Meets Finance",
    page_icon="🥑",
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

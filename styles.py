import streamlit as st

def apply_custom_styles():
    st.markdown("""
        <style>
        .metric-card {
            background-color: #f7f8f6;
            padding: 15px;
            border-radius: 10px;
            text-align: left;
        }
        .metric-label { font-size: 14px; color: #555; margin-bottom: 5px; }
        .metric-value { font-size: 28px; font-weight: bold; color: #111; margin: 0; }
        .metric-value-green { font-size: 28px; font-weight: bold; color: #2ca02c; margin: 0; }
        /* NEW: Added a red style for negative balances */
        .metric-value-red { font-size: 28px; font-weight: bold; color: #de2d26; margin: 0; }
        </style>
    """, unsafe_allow_html=True)
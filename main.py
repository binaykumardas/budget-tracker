import streamlit as st
from data import init_data, get_summary_metrics
from styles import apply_custom_styles
from components import render_top_metrics, render_budget_progress, render_add_transaction_form, render_budget_settings
from charts import render_category_donut_chart, render_monthly_trend_chart

st.set_page_config(page_title="Budget Tracker", layout="wide", initial_sidebar_state="expanded")

def main():
    apply_custom_styles()
    init_data()
    
    # --- THIS LINE SHOWS THE SIDEBAR ---
    render_budget_settings()
    
    metrics = get_summary_metrics()
    
    render_top_metrics(metrics)
    st.write("---")
    
    render_budget_progress(metrics["spent_per_category"])
    st.write("---")
    
    col1, col2 = st.columns(2)
    with col1:
        render_category_donut_chart(metrics["spent_per_category"])
    with col2:
        render_monthly_trend_chart(metrics["total_spent"])
    st.write("---")
    
    render_add_transaction_form()

if __name__ == "__main__":
    main()
import streamlit as st
import pandas as pd
import plotly.express as px
from data import CATEGORY_COLORS

def render_category_donut_chart(spent_per_category):
    st.subheader("Spending by category", anchor=False)
    
    plot_data = pd.DataFrame(list(spent_per_category.items()), columns=['Category', 'Amount'])
    plot_data = plot_data[plot_data['Amount'] > 0]
    
    fig_donut = px.pie(
        plot_data, values='Amount', names='Category', hole=0.6,
        color='Category', color_discrete_map=CATEGORY_COLORS
    )
    fig_donut.update_traces(textinfo='none')
    fig_donut.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), height=300)
    
    # --- NEW: Added config to hide the toolbar ---
    st.plotly_chart(fig_donut, use_container_width=True, config={'displayModeBar': False})

def render_monthly_trend_chart(total_spent):
    st.subheader("Monthly spending trend", anchor=False)
    
    trend_data = pd.DataFrame({
        "Month":["Nov", "Dec", "Jan", "Feb", "Mar", "Apr"],
        "Spent":[1200, 1100, 2100, 3100, 2300, total_spent]
    })
    
    fig_bar = px.bar(trend_data, x="Month", y="Spent")
    fig_bar.update_traces(marker_color='#a7a1f5', marker_line_width=0, opacity=0.9, width=0.6)
    fig_bar.update_layout(
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=0, b=0, l=0, r=0), height=300,
        xaxis=dict(title="", showgrid=False, linecolor="#eee"),
        yaxis=dict(title="", showgrid=True, gridcolor="#eee", tickprefix="₹", tickformat=".2s")
    )
    
    # --- NEW: Added config to hide the toolbar ---
    st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})
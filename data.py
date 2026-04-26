import streamlit as st
import pandas as pd

CATEGORY_COLORS = {
    "Food": "#1b9e77", "Transport": "#3182bd", "Shopping": "#756bb1",
    "Bills": "#e6550d", "Health": "#de2d26", "Other": "#d9d9d9"
}

def init_data():
    """Initializes dummy data and default budgets in session state."""
    if 'transactions' not in st.session_state:
        st.session_state.transactions = pd.DataFrame([
            {"Date": "2024-04-01", "Description": "Groceries", "Amount": 0, "Category": "Food"},
            {"Date": "2024-04-02", "Description": "Bus Pass", "Amount": 0, "Category": "Transport"},
            {"Date": "2024-04-03", "Description": "Shoes", "Amount": 0, "Category": "Shopping"},
            {"Date": "2024-04-04", "Description": "Electricity", "Amount": 0, "Category": "Bills"},
            {"Date": "2024-04-05", "Description": "Pharmacy", "Amount": 0, "Category": "Health"},
        ])
        
    # NEW: Store budgets in memory so the user can change them dynamically
    if 'budgets' not in st.session_state:
        st.session_state.budgets = {
            "Food": 0, "Transport": 0, "Shopping": 0, 
            "Bills": 0, "Health": 0, "Other": 0
        }

def get_summary_metrics():
    df = st.session_state.transactions
    spent_per_category = df.groupby("Category")["Amount"].sum().to_dict()
    
    total_spent = sum(spent_per_category.values())
    
    # NEW: Calculate total budget based on the user's dynamic settings
    total_budget = sum(st.session_state.budgets.values())
    
    remaining = total_budget - total_spent
    percent_used = int((total_spent / total_budget) * 100) if total_budget > 0 else 0
    
    return {
        "total_budget": total_budget,
        "total_spent": total_spent,
        "remaining": remaining,
        "percent_used": percent_used,
        "spent_per_category": spent_per_category
    }

def add_transaction(description, amount, category):
    new_data = pd.DataFrame([{
        "Date": pd.Timestamp.now().strftime("%Y-%m-%d"),
        "Description": description, 
        "Amount": amount, 
        "Category": category
    }])
    st.session_state.transactions = pd.concat([st.session_state.transactions, new_data], ignore_index=True)
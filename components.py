import streamlit as st
from data import CATEGORY_COLORS, add_transaction

def render_budget_settings():
    """Renders a sidebar to let the user dynamically adjust budgets."""
    st.sidebar.title("⚙️ Budget Settings")
    st.sidebar.write("Adjust your maximum allowed budget for each category:")
    
    with st.sidebar.form("budget_settings_form"):
        new_budgets = {}
        # Loop through existing budgets and create an input box for each
        for cat, current_budget in st.session_state.budgets.items():
            new_budgets[cat] = st.number_input(
                f"{cat} Budget (₹)", 
                min_value=0, 
                value=int(current_budget), 
                step=500
            )
            
        submitted = st.form_submit_button("Save Budgets", use_container_width=True)
        if submitted:
            # Overwrite old budgets with the user's new inputs
            st.session_state.budgets = new_budgets
            st.success("Budgets updated successfully!")
            st.rerun()
            
    # BONUS: Let the user add entirely new categories dynamically!
    st.sidebar.write("---")
    st.sidebar.write("➕ Add New Category")
    with st.sidebar.form("add_cat_form", clear_on_submit=True):
        new_cat_name = st.text_input("Category Name")
        new_cat_budget = st.number_input("Monthly Budget (₹)", min_value=0, step=500)
        added = st.form_submit_button("Add Category", use_container_width=True)
        
        if added and new_cat_name:
            st.session_state.budgets[new_cat_name] = new_cat_budget
            st.rerun()

def render_top_metrics(metrics):
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Monthly budget</div><p class="metric-value">₹{metrics["total_budget"]:,}</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Spent (Apr)</div><p class="metric-value">₹{metrics["total_spent"]:,}</p></div>', unsafe_allow_html=True)
    with col3:
        remaining_val = metrics["remaining"]
        color_class = "metric-value-red" if remaining_val < 0 else "metric-value-green"
        
        st.markdown(f'<div class="metric-card"><div class="metric-label">Remaining</div><p class="{color_class}">₹{remaining_val:,}</p></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Used</div><p class="metric-value">{metrics["percent_used"]}%</p></div>', unsafe_allow_html=True)

def render_budget_progress(spent_per_category):
    st.subheader("BUDGET PROGRESS", anchor=False)
    
    # Read dynamically from memory now instead of hardcoded variable
    for cat, budget in st.session_state.budgets.items():
        spent = spent_per_category.get(cat, 0)
        percent = int((spent / budget) * 100) if budget > 0 else 0
        color = CATEGORY_COLORS.get(cat, "#d9d9d9") # Falls back to gray for new categories
        
        progress_html = f"""
        <div style="display: flex; align-items: center; margin-bottom: 8px; font-family: sans-serif;">
            <div style="width: 120px; font-size: 15px; color: #333;">{cat}</div>
            <div style="flex-grow: 1; background-color: #f4f4f4; border-radius: 10px; margin: 0 15px; height: 12px; overflow: hidden;">
                <div style="width: {min(percent, 100)}%; background-color: {color}; height: 100%; border-radius: 10px;"></div>
            </div>
            <div style="width: 40px; text-align: right; font-size: 14px; color: #333;">{percent}%</div>
            <div style="width: 120px; text-align: right; font-size: 14px; color: #666;">₹{spent:,} / ₹{budget:,}</div>
        </div>
        """
        st.markdown(progress_html, unsafe_allow_html=True)

def render_add_transaction_form():
    st.subheader("ADD TRANSACTION", anchor=False)
    with st.form("add_transaction_form", clear_on_submit=True):
        col_desc, col_amt, col_cat, col_btn = st.columns([3, 2, 2, 1])
        with col_desc:
            new_desc = st.text_input("Description", placeholder="Description", label_visibility="collapsed")
        with col_amt:
            new_amt = st.number_input("Amount (₹)", min_value=0.0, step=10.0, format="%.2f", label_visibility="collapsed")
        with col_cat:
            # Dropdown menu updates automatically if user adds a new category!
            new_cat = st.selectbox("Category", list(st.session_state.budgets.keys()), label_visibility="collapsed")
        with col_btn:
            submitted = st.form_submit_button("Add", use_container_width=True)

        if submitted:
            if new_desc and new_amt > 0:
                add_transaction(new_desc, new_amt, new_cat)
                st.success("Transaction Added!")
                st.rerun()
            else:
                st.error("Please enter a valid description and amount.")
import streamlit as st
import pandas as pd
import uuid
import os
import sys
from datetime import datetime

# ==============================================================================
# GLOBAL SECURITY LAYER CONFIGURATION
# ==============================================================================
ADMIN_PASSWORD = "LSSRV"  # Change this text string to your chosen password

# Setup absolute path mappings dynamically
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.utils import (
    load_orders, search_orders_flexible, update_order_status, 
    calculate_eta, get_status_ui_meta, get_db_connection, init_db
)

st.set_page_config(page_title="Logistics Flow System", layout="wide", page_icon="🚚")

# ==============================================================================
# ZERO-FILE DIRECT RUN PRODUCTION INLINE CSS INJECTION BLOCK (NO WARNING CODES)
# ==============================================================================
pure_embedded_css_framework = """
<style>
    /* 1. APP BASE CONFIGURATION CONTRAST */
    .stApp {
        background-color: #F8FAFC !important;
    }

    /* 2. PREMIUM DEEP CHARCOAL BLACK SIDEBAR GATEWAY DESIGN */
    [data-testid="stSidebar"] {
        background-color: #0F172A !important; /* Rich Dark Charcoal Black */
        border-right: 2px solid #1E293B !important;
    }

    /* FORCE SIDEBAR RADIO BUTTON TEXT AND LABELS VISIBILITY */
    [data-testid="stSidebar"] label, 
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] div[data-testid="stWidgetLabel"] p,
    [data-testid="stSidebar"] span {
        color: #F8FAFC !important; /* Solid Bright White/Slate-grey Contrast */
        font-size: 1rem !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* Sidebar Naming Headings Controls */
    .sidebar-header-title {
        color: #FFFFFF !important;
        font-size: 1.6rem !important;
        font-weight: 800 !important;
        margin-bottom: 5px !important;
    }
    .sidebar-header-subtitle {
        color: #94A3B8 !important;
        font-size: 0.85rem !important;
        font-weight: 400 !important;
        margin-bottom: 20px !important;
    }

    /* 3. HEADINGS CONFIGURATIONS */
    h1 {
        color: #0F172A !important;
        font-weight: 800 !important;
    }

    /* 4. DYNAMIC HORIZONTAL TIMELINE STEPPER STRUCTURAL BAR LAYOUT RULES */
    .timeline-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        position: relative;
        margin: 2rem auto;
        padding: 0 40px;
        max-width: 95%;
    }

    .timeline-track {
        position: absolute;
        top: 50%;
        left: 40px;
        right: 40px;
        height: 6px;
        background-color: #E2E8F0; /* Grey Inactive Baseline Track Line */
        z-index: 1;
        transform: translateY(-50%);
        border-radius: 10px;
    }

    .timeline-progress-fill {
        height: 100%;
        background-color: #0F766E !important; /* Premium Active Teal Segment Fill Line */
        border-radius: 10px;
        transition: width 0.5s ease-in-out;
    }

    .timeline-node {
        position: relative;
        z-index: 2;
        background-color: #FFFFFF;
        border: 4px solid #94A3B8;
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        color: #475569;
        transition: all 0.3s ease;
    }

    .timeline-node.active {
        border-color: #0F766E !important;
        background-color: #0F766E !important;
        color: #FFFFFF !important;
        box-shadow: 0 0 0 6px rgba(15, 118, 110, 0.25);
    }

    .timeline-node.completed {
        border-color: #0F766E !important;
        background-color: #0F766E !important;
        color: #FFFFFF !important;
    }

    .timeline-label-txt {
        text-align: center !important;
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        color: #64748B !important;
        text-transform: uppercase;
    }
    .lbl-active {
        color: #0F766E !important; /* Active step label converts to Teal color grid */
    }

    /* 5. METRIC CARDS CONFIGURATION */
    div[data-testid="stMetricSimpleValue"] {
        color: #0F766E !important;
        font-weight: 800 !important;
    }

    /* 6. DATA TABLES AND FORMS DESIGN */
    div[data-testid="stForm"] {
        border: 1px solid #E2E8F0 !important;
        border-radius: 14px !important;
        background-color: #FFFFFF !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
</style>
"""
st.markdown(pure_embedded_css_framework, unsafe_allow_html=True)

# Ensure database structural layout schemas exist right from application boot initialization
init_db()

# ==============================================================================
# SECURE SIDEBAR LOG NAVIGATION LAYOUT (FIXED VISIBILITY)
# ==============================================================================
st.sidebar.markdown('<p class="sidebar-header-title">🏁 App Navigation</p>', unsafe_allow_html=True)
st.sidebar.markdown('<p class="sidebar-header-subtitle">Switch interfaces smoothly without database freezing loops.</p>', unsafe_allow_html=True)

app_mode = st.sidebar.radio(
    "Go To Interface Panel:", 
    ["🛍️ Customer Portal (Place Order)", "⚙️ Logistics OpsCenter (Admin Control)", "🔍 Live Package Tracker (Check Status)"],
    key="navigation_radio_panel"
)

st.sidebar.markdown("<br><br><p style='text-align: center; color: #64748B; font-size: 0.8rem;'>© 2026 Logistics Flow System</p>", unsafe_allow_html=True)

st.markdown("---")

# ==============================================================================
# INTERFACE MODULE 1: CUSTOMER ORDER ENTRY PLACE (RESTORED SUBMIT BUTTON)
# ==============================================================================
if app_mode == "🛍️ Customer Portal (Place Order)":
    st.title("🛍️ Create Production Order Entry")
    st.markdown("Populate parameters to register custom dynamic inventory logs instantly.")
    
    with st.form("new_order_submission_form", clear_on_submit=True):
        col_u1, col_u2 = st.columns(2)
        with col_u1:
            customer_input_name = st.text_input("Customer Beneficiary Full Name", placeholder="Enter customer name")
            customer_input_phone = st.text_input("Mobile Registry Contact Number", placeholder="Enter phone number")
        with col_u2:
            customer_input_items = st.text_input("Line Items / Consignment Inventory Description", placeholder="e.g., Laptop, Wireless Mouse")
            customer_input_amount = st.number_input("Invoice Total Evaluation Amount ($)", min_value=1.0, value=50.0, step=5.0)
            
        customer_input_address = st.text_area("Primary Shipping Endpoint Destination Address", placeholder="Enter address")
        submit_order_btn = st.form_submit_button("Submit & Authorize Order Insertion", use_container_width=True, type="primary")
        
    if submit_order_btn:
        if customer_input_name and customer_input_phone and customer_input_address and customer_input_items:
            generated_transaction_id = f"ORD{uuid.uuid4().hex[:4].upper()}"
            order_timestamp_string = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO orders (order_id, customer_name, customer_phone, delivery_address, items, total_amount, order_status, driver_name, order_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (generated_transaction_id, customer_input_name, customer_input_phone, customer_input_address, customer_input_items, customer_input_amount, "Pending", "Unassigned", order_timestamp_string))
            conn.commit()
            conn.close()
            
            st.success("🎉 Transaction Completed: Order Registered Successfully!")
            st.code(f"Your Live Master Tracking Key Code ID: {generated_transaction_id}", language="text")
            st.balloons()
        else:
            st.error("❌ Please populate all required profile input parameters fields.")

# ==============================================================================
# INTERFACE MODULE 2: OPERATIONS CONTROL ROOM (WITH LOGIN ACCESS GATE)
# ==============================================================================
elif app_mode == "⚙️ Logistics OpsCenter (Admin Control)":
    
    if "admin_authenticated" not in st.session_state:
        st.session_state["admin_authenticated"] = False

    if not st.session_state["admin_authenticated"]:
        st.title("🔒 OpsCenter Fleet Management Control")
        st.markdown("---")
        st.subheader("Secure Administrator Access Required")
        
        input_pass = st.text_input("Enter Admin Security Password:", type="password", placeholder="••••••••")
        
        if st.button("Unlock Admin Panel", use_container_width=True, type="primary"):
            if input_pass == ADMIN_PASSWORD:
                st.session_state["admin_authenticated"] = True
                st.success("Access Granted! Loading secure metrics...")
                st.rerun()
            else:
                st.error("Access Denied! Incorrect security credentials.")
                
    else:
        st.title("📦 OpsCenter Fleet Management Control")
        
        auth_status_col, logout_col = st.columns([4, 1])
        with auth_status_col:
            st.markdown("🔓 *Authenticated Session Active as System Administrator*")
        with logout_col:
            if st.button("Secure Logout", use_container_width=True):
                st.session_state["admin_authenticated"] = False
                st.rerun()
                
        st.markdown("Real-time logistical tracking matrix pipeline controls.")
        st.write("---")
        
        current_live_records = load_orders()
            
        if not current_live_records:
            st.info("💡 Application Database State: EMPTY. Please register shipping records manually.")
        else:
            total_delivered_units = sum(1 for o in current_live_records if o['order_status'] == 'Delivered')
            active_pipeline_units = sum(1 for o in current_live_records if o['order_status'] in ['Pending', 'Dispatched', 'Out for Delivery'])
            gross_pipeline_valuation = sum(o['total_amount'] for o in current_live_records)
            
            m_col1, m_col2, m_col3 = st.columns(3)
            with m_col1:
                st.metric(label="Fulfillment Complete Count", value=total_delivered_units)
            with m_col2:
                st.metric(label="Active Transit Load Count", value=active_pipeline_units)
            with m_col3:
                st.metric(label="Gross Pipeline System Valuation", value=f"${gross_pipeline_valuation:,.2f}")
                
            st.markdown("<br>", unsafe_allow_html=True)
            view_layout_left, update_layout_right = st.columns([3, 2])
            
            with view_layout_left:
                st.markdown("### 📋 Production SQL Relational Table")
                data_frame_view = pd.DataFrame(current_live_records)
                st.dataframe(data_frame_view[['order_id', 'customer_name', 'items', 'total_amount', 'order_status', 'driver_name']], use_container_width=True, hide_index=True)
                
            with update_layout_right:
                st.markdown("### ⚙️ Live SQL Query Transaction Control Mutation")
                with st.container(border=True):
                    available_order_id_keys = [o['order_id'] for o in current_live_records]
                    selected_target_id = st.selectbox("Select Target Order Tracking ID", available_order_id_keys, key="admin_target_selectbox_id")
                    
                    target_record_profile = next(o for o in current_live_records if o['order_id'] == selected_target_id)
                    milestone_status_phases = ["Pending", "Dispatched", "Out for Delivery", "Delivered"]
                    initial_index_phase = milestone_status_phases.index(target_record_profile['order_status'].title() if target_record_profile['order_status'].title() in milestone_status_phases else "Pending")
                    
                    mutated_status_selection = st.selectbox("Update Lifecycle Status Phase Selection", milestone_status_phases, index=initial_index_phase, key="admin_status_mutate_select")
                    mutated_driver_entry = st.text_input("Assign Field Courier Delivery Driver Asset Name", value=target_record_profile['driver_name'], key="admin_driver_mutate_entry")
                    
                    if st.button("Execute SQL UPDATE Committal Transaction", use_container_width=True, type="primary"):
                        update_order_status(selected_target_id, mutated_status_selection, mutated_driver_entry)
                        st.toast(f"SQL UPDATE Command Committed Successfully for Reference ID: {selected_target_id}!", icon="⚡")
                        st.rerun()

# ==============================================================================
# INTERFACE MODULE 3: PACKAGE LOOKUP ENGINE (DYNAMIC TIMELINE STEPPER BAR)
# ==============================================================================
elif app_mode == "🔍 Live Package Tracker (Check Status)":
    st.title("🔍 Live Package Routing Pipeline Audit Engine")
    
    user_lookup_scenario_mode = st.radio("Choose profile lookup parameter criteria choice:", ["Order Tracking ID Reference Key", "Name / Mobile Identity Field Lookup"], horizontal=True, key="tracker_scenario_choice")
    
    if user_lookup_scenario_mode == "Order Tracking ID Reference Key":
        user_search_string_entry = st.text_input("Enter Active Order Reference ID Code", placeholder="e.g., ORDE9A2", key="tracker_id_input_str")
    else:
        user_search_string_entry = st.text_input("Enter Registered Customer Full Name or Contact Phone Number", placeholder="e.g., Nitin Kumar", key="tracker_name_input_str")
        
    if user_search_string_entry:
        execution_query_matches = search_orders_flexible(user_search_string_entry)
        
        if not execution_query_matches:
            st.error(f"❌ Target Missed: No shipping profiles located matching entry: '{user_search_string_entry}'")
        else:
            if len(execution_query_matches) > 1:
                st.info(f"💡 Multiple entries detected ({len(execution_query_matches)} matches found).")
                multiple_record_mapping = {f"{r['order_id']} - {r['items']}": r for r in execution_query_matches}
                user_isolated_key_choice = st.selectbox("Isolate specific manifest track record profile:", list(multiple_record_mapping.keys()), key="tracker_isolation_box")
                target_selected_profile_record = multiple_record_mapping[user_isolated_key_choice]
            else:
                target_selected_profile_record = execution_query_matches[0]
                
            status_phase_metric = target_selected_profile_record['order_status']
            ui_component_meta = get_status_ui_meta(status_phase_metric)
            numeric_step_index = ui_component_meta["step"]
            
            st.success(f"✅ Identity Verified: File Target Located for Manifest Code: `{target_selected_profile_record['order_id']}`")
            
            st.markdown("### 🗺️ Delivery Progress Steps")
            
            milestone_titles = ["ORDER PLACED", "📦 SHIPPED", "🚚 OUT FOR DELIVERY", "🏁 DELIVERED"]
            
            step_pct = 0
            if numeric_step_index == 2: step_pct = 33
            elif numeric_step_index == 3: step_pct = 66
            elif numeric_step_index == 4: step_pct = 100
            
            html_stepper = f"""
            <div class="timeline-container">
                <div class="timeline-track">
                    <div class="timeline-progress-fill" style="width: {step_pct}%;"></div>
                </div>
                <div class="timeline-node {"completed" if numeric_step_index >= 1 else "active"}">1</div>
                <div class="timeline-node {"completed" if numeric_step_index > 2 else ("active" if numeric_step_index == 2 else "")}">2</div>
                <div class="timeline-node {"completed" if numeric_step_index > 3 else ("active" if numeric_step_index == 3 else "")}">3</div>
                <div class="timeline-node {"completed" if numeric_step_index == 4 else ""}">4</div>
            </div>
            """
            st.markdown(html_stepper, unsafe_allow_html=True)
            
            m_lbl1, m_lbl2, m_lbl3, m_lbl4 = st.columns(4)
            with m_lbl1: st.markdown(f"<p class='timeline-label-txt {'lbl-active' if numeric_step_index >= 1 else ''}'>{milestone_titles[0]}</p>", unsafe_allow_html=True)
            with m_lbl2: st.markdown(f"<p class='timeline-label-txt {'lbl-active' if numeric_step_index >= 2 else ''}'>{milestone_titles[1]}</p>", unsafe_allow_html=True)
            with m_lbl3: st.markdown(f"<p class='timeline-label-txt {'lbl-active' if numeric_step_index >= 3 else ''}'>{milestone_titles[2]}</p>", unsafe_allow_html=True)
            with m_lbl4: st.markdown(f"<p class='timeline-label-txt {'lbl-active' if numeric_step_index == 4 else ''}'>{milestone_titles[3]}</p>", unsafe_allow_html=True)
            
            st.info(f"**Current Logistics Lifecycle Status State Metrics:** {status_phase_metric.upper()}")
            
            with st.container(border=True):
                st.markdown("#### Detailed Manifest Data Log Summary Report")
                st.write(f"👤 **Customer Beneficiary Target:** {target_selected_profile_record['customer_name']}")
                st.write(f"📦 **Consignment Manifesto Lines:** {target_selected_profile_record['items']}")
                st.write(f"💵 **Financial Invoice Evaluation Cost:** ${target_selected_profile_record['total_amount']:.2f}")
                st.write(f"🏢 **Shipping Endpoint Destination:** {target_selected_profile_record['delivery_address']}")
                st.write(f"🏎️ **Assigned Field Fleet Courier Driver:** {target_selected_profile_record['driver_name']}")
                
                calculated_eta_arrival_window = calculate_eta(target_selected_profile_record['dispatch_time'], status_phase_metric)
                st.write(f"⏳ **Route Estimation Arrival Target Window (ETA):** {calculated_eta_arrival_window}")
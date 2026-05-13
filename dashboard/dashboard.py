import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu

# PAGE CONFIG
st.set_page_config(
    page_title="Email Automation Dashboard",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CUSTOM CSS
st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.metric-card {
    background: linear-gradient(135deg, #1e3a8a, #2563eb);
    padding: 20px;
    border-radius: 15px;
    color: white;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
}

.small-text {
    color: #9ca3af;
    font-size: 14px;
}

.big-number {
    font-size: 38px;
    font-weight: bold;
}

.section-title {
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:

    st.markdown("# 📧 Email")
    st.caption("Automation Platform")

    selected = option_menu(
        menu_title="Navigation",
        options=[
            "Dashboard",
            "Contacts",
            "Reports",
            "Logs",
            "Analytics"
        ],
        icons=[
            "speedometer2",
            "people",
            "file-earmark-bar-graph",
            "journal-text",
            "graph-up-arrow"
        ],
        default_index=0
    )

# FILE PATHS
contacts_path = "data/contacts.csv"
report_path = "outputs/email_report.csv"
log_path = "logs/automation.log"

# LOAD DATA
contacts_df = pd.DataFrame()
report_df = pd.DataFrame()

if os.path.exists(contacts_path):
    contacts_df = pd.read_csv(contacts_path)

if os.path.exists(report_path):
    report_df = pd.read_csv(report_path)
    report_df.columns = report_df.columns.str.strip().str.lower()

# CALCULATIONS
total_contacts = len(contacts_df)

success_count = 0
failed_count = 0

if not report_df.empty:

    success_count = len(
        report_df[
            report_df["status"].astype(str).str.contains(
                "SUCCESS",
                case=False,
                na=False
            )
        ]
    )

    failed_count = len(
        report_df[
            report_df["status"].astype(str).str.contains(
                "FAILED",
                case=False,
                na=False
            )
        ]
    )

# DASHBOARD PAGE
if selected == "Dashboard":

    st.markdown(
        "<div class='section-title'>📧 Email Automation Dashboard</div>",
        unsafe_allow_html=True
    )

    st.caption(
        "Professional Email Reminder & Automation Management Platform"
    )

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-text">📋 Total Contacts</div>
            <div class="big-number">{total_contacts}</div>
            <div class="small-text">+ Active Users</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-text">✅ Emails Sent</div>
            <div class="big-number">{success_count}</div>
            <div class="small-text">+ Successful Delivery</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-text">📅 Scheduled</div>
            <div class="big-number">{total_contacts}</div>
            <div class="small-text">+ Queue Active</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="small-text">🖥 System Status</div>
            <div class="big-number">Online</div>
            <div class="small-text">✔ Running</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # CHARTS
    chart_col1, chart_col2 = st.columns([2,1])

    with chart_col1:

        analytics_data = pd.DataFrame({
            "Category": [
                "Contacts",
                "Emails",
                "Scheduled"
            ],
            "Count": [
                total_contacts,
                success_count,
                total_contacts
            ]
        })

        bar_fig = px.bar(
            analytics_data,
            x="Category",
            y="Count",
            text="Count",
            title="📊 System Analytics"
        )

        bar_fig.update_layout(
            template="plotly_dark",
            height=400
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    with chart_col2:

        pie_fig = go.Figure(
            data=[
                go.Pie(
                    labels=["Delivered", "Failed"],
                    values=[success_count, failed_count],
                    hole=.6
                )
            ]
        )

        pie_fig.update_layout(
            template="plotly_dark",
            title="📨 Delivery Status",
            height=400
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    # RECENT ACTIVITY
    st.markdown("## 📌 Recent Activity")

    st.success("✅ Contact Added Successfully")
    st.info("📨 Reminder Scheduled")
    st.warning("⚠ SMTP Server Connected")
    st.success("✅ Reports Generated")

# CONTACTS PAGE
elif selected == "Contacts":

    st.title("📋 Contact Management")

    if not contacts_df.empty:

        st.dataframe(
            contacts_df,
            use_container_width=True
        )

        st.download_button(
            "⬇ Download Contacts",
            contacts_df.to_csv(index=False),
            file_name="contacts.csv",
            mime="text/csv"
        )

# REPORTS PAGE
elif selected == "Reports":

    st.title("📊 Email Reports")

    if not report_df.empty:

        st.dataframe(
            report_df,
            use_container_width=True
        )

        st.download_button(
            "⬇ Download Reports",
            report_df.to_csv(index=False),
            file_name="email_report.csv",
            mime="text/csv"
        )

# LOGS PAGE
elif selected == "Logs":

    st.title("📝 System Logs")

    if os.path.exists(log_path):

        with open(log_path, "r") as file:

            logs = file.read()

        st.text_area(
            "Logs",
            logs,
            height=500
        )

# ANALYTICS PAGE
elif selected == "Analytics":

    st.title("📈 Advanced Analytics")

    line_data = pd.DataFrame({
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
        "Emails": [5, 8, 12, 7, 15]
    })

    line_fig = px.line(
        line_data,
        x="Day",
        y="Emails",
        markers=True,
        title="Weekly Email Performance"
    )

    line_fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        line_fig,
        use_container_width=True
    )

import streamlit as st
import sqlite3
import io

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape

from register import register_page
from login import login_page
from health_data import health_monitoring_page
from dashboard import dashboard_page
from history_page import health_history_page
from profile import profile_page
from database import create_database, DB_PATH


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Smart Community Health Monitoring",
    page_icon="🏥",
    layout="wide"
)


# =====================================
# LAVENDER BLUE THEME
# =====================================

st.markdown("""
<style>

[data-testid="stAppViewContainer"] {
    background: #E8EEF8 !important;
}

[data-testid="stMain"] {
    background: transparent;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #344B70 !important;
    font-weight: 700;
}

p {
    color: #4F607D;
}

[data-testid="stSidebar"] {
    background: #C8D5EB;
}

[data-testid="stSidebar"] * {
    color: #344B70 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.55);
    border-radius: 12px;
    padding: 9px;
    margin: 5px 0;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #FFFFFF;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #D9E2F1;
    border-radius: 18px;
    box-shadow: 0 5px 18px rgba(65,85,125,0.08);
    padding: 12px;
}

[data-testid="stVerticalBlockBorderWrapper"] h1,
[data-testid="stVerticalBlockBorderWrapper"] h2,
[data-testid="stVerticalBlockBorderWrapper"] h3 {
    color: #40577D !important;
}

.stButton > button {
    background: #7189B8;
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #536F9F;
    color: white !important;
}

.stDownloadButton > button {
    background: #657FAE;
    color: white !important;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #536F9F;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
    border-color: #C8D5EB;
}

div[data-testid="stMetric"] {
    background: #F5F7FC;
    padding: 18px;
    border-radius: 15px;
    border-left: 4px solid #849BC5;
}

div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 15px;
}

.footer-text {
    text-align: center;
    color: #53698F;
    font-weight: 600;
    padding: 15px;
}

hr {
    border-color: #D2DCEC;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# DATABASE
# =====================================

create_database()


# =====================================
# SIDEBAR
# =====================================

st.sidebar.markdown("# 🏥 Health Monitor")

st.sidebar.markdown(
    "### Smart Healthcare System"
)

st.sidebar.divider()

if st.session_state.get("logged_in", False):

    st.sidebar.success(
        "Welcome " + st.session_state["user_name"]
    )


menu_options = [
    "Home",
    "Dashboard",
    "Profile",
    "Register",
    "Login",
    "Health Monitoring",
    "Health History",
    "Download PDF Report",
    "Alerts",
    "Logout"
]


menu_icons = {
    "Home": "🏠",
    "Dashboard": "📊",
    "Profile": "👤",
    "Register": "📝",
    "Login": "🔐",
    "Health Monitoring": "❤️",
    "Health History": "🕘",
    "Download PDF Report": "📄",
    "Alerts": "🔔",
    "Logout": "🚪"
}


menu = st.sidebar.radio(
    "Navigate",
    menu_options,
    format_func=lambda option:
        f"{menu_icons[option]}  {option}",
    key="main_menu"
)

st.sidebar.divider()

st.sidebar.markdown(
    "💜 Healthy People\n\nHealthy Community"
)


# =====================================
# HOME PAGE
# =====================================

if menu == "Home":

    st.markdown(
        "### SMART HEALTHCARE • HEALTH TRACKING • EARLY WARNING SYSTEM"
    )

    st.title(
        "🏥 Smart Community Health Monitoring"
    )

    with st.container(border=True):

        st.markdown(
            "## Your Health, Our Priority ♡"
        )

        st.subheader(
            "Welcome to Smart Community Health Monitoring "
            "and Early Warning System."
        )

        st.write(
            "Monitor basic health information, maintain health "
            "records and identify readings that may need attention."
        )

    st.write("")

    st.markdown("## 🌟 Our Main Features")

    col1, col2, col3 = st.columns(3)

    with col1:

        with st.container(border=True):

            st.markdown("### 👤 User Account")

            st.write(
                "Register and securely access your account."
            )

    with col2:

        with st.container(border=True):

            st.markdown("### ❤️ Health Monitoring")

            st.write(
                "Monitor temperature, heart rate, "
                "blood pressure and symptoms."
            )

    with col3:

        with st.container(border=True):

            st.markdown("### 🚨 Early Alerts")

            st.write(
                "Identify selected health warning conditions."
            )

    st.write("")


# =====================================
# DASHBOARD
# =====================================

elif menu == "Dashboard":

    dashboard_page()


# =====================================
# PROFILE
# =====================================

elif menu == "Profile":

    profile_page()


# =====================================
# REGISTER
# =====================================

elif menu == "Register":

    register_page()


# =====================================
# LOGIN
# =====================================

elif menu == "Login":

    login_page()


# =====================================
# HEALTH MONITORING
# =====================================

elif menu == "Health Monitoring":

    health_monitoring_page()


# =====================================
# HEALTH HISTORY
# =====================================

elif menu == "Health History":

    health_history_page()


# =====================================
# PDF HEALTH REPORT DOWNLOAD
# =====================================

elif menu == "Download PDF Report":

    st.title("📄 Download Health Report")

    st.write(
        "Download your health monitoring records "
        "as a PDF document."
    )

    try:

        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, name, age, temperature,
                       heart_rate, blood_pressure, symptoms
                FROM health_records
                ORDER BY id DESC
            """)

            records = cursor.fetchall()

        if records:

            buffer = io.BytesIO()

            doc = SimpleDocTemplate(
                buffer,
                pagesize=A4
            )

            styles = getSampleStyleSheet()

            content = []

            content.append(
                Paragraph(
                    "Smart Community Health Report",
                    styles["Title"]
                )
            )

            content.append(Spacer(1, 20))

            content.append(
                Paragraph(
                    f"Total Health Records: {len(records)}",
                    styles["Normal"]
                )
            )

            content.append(Spacer(1, 20))

            table_data = [
                [
                    "ID",
                    "Name",
                    "Age",
                    "Temp",
                    "Heart Rate",
                    "BP",
                    "Symptoms"
                ]
            ]

            for record in records:

                table_data.append([
                    str(record[0]),
                    escape(str(record[1] or "")),
                    str(record[2]),
                    str(record[3]),
                    str(record[4]),
                    escape(str(record[5] or "")),
                    escape(str(record[6] or "None"))
                ])

            table = Table(
                table_data,
                repeatRows=1,
                colWidths=[
                    25, 75, 30, 45, 55, 55, 160
                ]
            )

            table.setStyle(TableStyle([

                ("BACKGROUND", (0, 0), (-1, 0),
                 colors.HexColor("#7189B8")),

                ("TEXTCOLOR", (0, 0), (-1, 0),
                 colors.white),

                ("GRID", (0, 0), (-1, -1),
                 0.5, colors.grey),

                ("ALIGN", (0, 0), (-1, -1),
                 "CENTER"),

                ("VALIGN", (0, 0), (-1, -1),
                 "MIDDLE"),

                ("FONTSIZE", (0, 0), (-1, -1), 8),

                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

                ("TOPPADDING", (0, 0), (-1, -1), 8)

            ]))

            content.append(table)

            content.append(Spacer(1, 20))

            content.append(
                Paragraph(
                    "Note: This report is for health monitoring "
                    "purposes only and is not a medical diagnosis.",
                    styles["Italic"]
                )
            )

            doc.build(content)

            pdf_data = buffer.getvalue()

            st.success(
                "Your health report is ready!"
            )

            st.download_button(
                label="📥 Download Health Report PDF",
                data=pdf_data,
                file_name="Health_Report.pdf",
                mime="application/pdf"
            )

        else:

            st.info(
                "No health records available. "
                "Please submit your health details first."
            )

    except Exception as e:

        st.error(f"PDF Generation Error: {e}")


# =====================================
# LOGOUT
# =====================================

elif menu == "Logout":

    st.header("🚪 Logout")

    if st.session_state.get("logged_in", False):

        st.write(
            "Are you sure you want to logout, "
            + st.session_state["user_name"] + "?"
        )

        if st.button("Confirm Logout"):

            for key in [
                "logged_in",
                "user_id",
                "user_name",
                "user_email"
            ]:

                st.session_state.pop(key, None)

            st.success("Logged out successfully!")

            st.rerun()

    else:

        st.info("You are not logged in.")


# =====================================
# ALERTS
# =====================================

elif menu == "Alerts":

    st.header("🚨 Early Warning Alerts")

    try:

        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT name, age, temperature, heart_rate,
                       blood_pressure, symptoms
                FROM health_records
                ORDER BY id DESC
                LIMIT 1
            """)

            record = cursor.fetchone()

        if record is None:

            st.info(
                "No health records available. "
                "Please submit your health details first."
            )

        else:

            name, age, temperature, heart_rate, bp, symptoms = record

            st.subheader("📋 Latest Health Report")

            col1, col2 = st.columns(2)

            with col1:

                st.write("**Name:**", name)
                st.write("**Age:**", age)
                st.write("**Temperature:**", temperature, "°C")

            with col2:

                st.write("**Heart Rate:**", heart_rate, "BPM")
                st.write("**Blood Pressure:**", bp)
                st.write("**Symptoms:**", symptoms or "None")

            st.divider()

            st.subheader("⚠️ Health Alerts")

            alerts = []

            if temperature >= 38:

                alerts.append(
                    "High body temperature detected."
                )

            if heart_rate > 100:

                alerts.append(
                    "Heart rate is above the selected limit."
                )

            elif heart_rate < 60:

                alerts.append(
                    "Heart rate is below the selected limit."
                )

            try:

                systolic, diastolic = map(
                    int, bp.split("/")
                )

                if systolic >= 140 or diastolic >= 90:

                    alerts.append(
                        "Blood pressure is elevated."
                    )

                elif systolic < 90 or diastolic < 60:

                    alerts.append(
                        "Blood pressure is low."
                    )

            except (ValueError, AttributeError):

                alerts.append(
                    "Please check the blood pressure format."
                )

            if symptoms:

                alerts.append(
                    "Symptoms reported: " + symptoms
                )

            if alerts:

                for alert in alerts:

                    st.warning("⚠️ " + alert)

            else:

                st.success(
                    "No warning detected based on these basic checks."
                )

            st.caption(
                "These are basic project alerts, not medical "
                "diagnoses. Consult a healthcare professional "
                "for medical concerns."
            )

    except sqlite3.Error as e:

        st.error(f"Database Error: {e}")


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    '<div class="footer-text">'
    '🏥 Smart Community Health Monitoring and Early Warning System'
    '<br><br>'
    'Healthy People • Healthy Community • A Healthier Tomorrow'
    '</div>',
    unsafe_allow_html=True
)

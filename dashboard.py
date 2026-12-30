
import streamlit as st
import sqlite3
import pandas as pd
from database import DB_PATH


def dashboard_page():

    # =================================
    # PROFESSIONAL DASHBOARD DESIGN
    # =================================

    st.markdown("""
    <style>

    /* Dashboard background */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(
            135deg,
            #EAF6FA 0%,
            #F7FBFD 50%,
            #E5F3F5 100%
        );
    }

    /* Main content spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Headings */
    h1, h2, h3 {
        color: #123B50 !important;
        font-weight: 700 !important;
    }

    /* Card styling */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #D5E8ED;
        border-radius: 18px;
        padding: 12px;
        box-shadow: 0 5px 18px rgba(20, 70, 90, 0.07);
    }

    /* Metric values */
    [data-testid="stMetricValue"] {
        color: #087F8C;
        font-size: 27px;
        font-weight: 700;
    }

    [data-testid="stMetricLabel"] {
        color: #426477;
        font-weight: 600;
    }

    /* Caption */
    [data-testid="stCaptionContainer"] {
        color: #607D8B;
    }

    /* Divider */
    hr {
        border-color: #C8E0E6;
    }

    /* Dataframe */
    [data-testid="stDataFrame"] {
        border: 1px solid #D5E8ED;
        border-radius: 12px;
        overflow: hidden;
    }

    </style>
    """, unsafe_allow_html=True)

    st.title("📊 Health Analytics Dashboard")

    st.caption(
        "Monitor health records, view vital trends "
        "and understand warning indicators."
    )

    try:

        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.cursor()

            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]

            cursor.execute("""
                SELECT id, name, age, temperature,
                       heart_rate, blood_pressure, symptoms
                FROM health_records
                ORDER BY id DESC
            """)

            records = cursor.fetchall()

        if not records:

            st.info(
                "No health records available. "
                "Please add health details first."
            )
            return

        df = pd.DataFrame(
            records,
            columns=[
                "Record ID",
                "Patient Name",
                "Age",
                "Temperature",
                "Heart Rate",
                "Blood Pressure",
                "Symptoms"
            ]
        )

        df["Temperature"] = pd.to_numeric(
            df["Temperature"], errors="coerce"
        )

        df["Heart Rate"] = pd.to_numeric(
            df["Heart Rate"], errors="coerce"
        )

        total_records = len(df)

        avg_temperature = df["Temperature"].mean()
        avg_heart_rate = df["Heart Rate"].mean()

        latest_bp = df.iloc[0]["Blood Pressure"]

        # WARNING CLASSIFICATION

        def check_warning(row):

            temp = row["Temperature"]
            hr = row["Heart Rate"]

            warning = False

            if pd.notna(temp) and temp >= 38:
                warning = True

            if pd.notna(hr) and (hr > 100 or hr < 60):
                warning = True

            bp = str(row["Blood Pressure"])

            try:
                systolic, diastolic = map(
                    int, bp.split("/")
                )

                if (
                    systolic >= 140 or diastolic >= 90
                    or systolic < 90 or diastolic < 60
                ):
                    warning = True

            except (ValueError, AttributeError):
                pass

            return warning

        df["Status"] = df.apply(
            check_warning, axis=1
        )

        warning_records = int(df["Status"].sum())
        normal_records = total_records - warning_records

        # =================================
        # HEALTH OVERVIEW
        # =================================

        st.markdown("## ❤️ Health Overview")

        c1, c2, c3 = st.columns(3)

        with c1:
            with st.container(border=True):
                st.markdown("### ❤️ Average Heart Rate")

                if pd.notna(avg_heart_rate):
                    st.metric("BPM", f"{avg_heart_rate:.1f}")
                else:
                    st.metric("BPM", "N/A")

        with c2:
            with st.container(border=True):
                st.markdown("### 🌡️ Average Temperature")

                if pd.notna(avg_temperature):
                    st.metric(
                        "Temperature",
                        f"{avg_temperature:.1f} °C"
                    )
                else:
                    st.metric("Temperature", "N/A")

        with c3:
            with st.container(border=True):
                st.markdown("### 🩺 Latest Blood Pressure")
                st.metric("Blood Pressure", str(latest_bp))

        # =================================
        # RECORD SUMMARY
        # =================================

        st.markdown("## 📋 Record Summary")

        c1, c2, c3 = st.columns(3)

        with c1:
            with st.container(border=True):
                st.metric("Total Users", total_users)

        with c2:
            with st.container(border=True):
                st.metric("Total Records", total_records)

        with c3:
            with st.container(border=True):
                st.metric("Warning Records", warning_records)

        # =================================
        # HEALTH TREND GRAPHS
        # =================================

        st.divider()

        st.markdown("## 📈 Patient Vitals Trend")

        trend_df = df.sort_values("Record ID")

        left, right = st.columns(2)

        with left:
            with st.container(border=True):

                st.markdown("### 🌡️ Temperature Trend")

                temperature_chart = trend_df.set_index(
                    "Record ID"
                )[["Temperature"]]

                st.line_chart(
                    temperature_chart,
                    use_container_width=True
                )

        with right:
            with st.container(border=True):

                st.markdown("### ❤️ Heart Rate Trend")

                heart_chart = trend_df.set_index(
                    "Record ID"
                )[["Heart Rate"]]

                st.line_chart(
                    heart_chart,
                    use_container_width=True
                )

        # =================================
        # HEALTH STATUS DISTRIBUTION
        # =================================

        st.divider()

        st.markdown("## 📊 Health Status Distribution")

        left, right = st.columns(2)

        with left:
            with st.container(border=True):

                st.markdown("### Health Record Status")

                status_df = pd.DataFrame({
                    "Status": [
                        "Within configured limits",
                        "Needs attention"
                    ],
                    "Records": [
                        normal_records,
                        warning_records
                    ]
                })

                st.bar_chart(
                    status_df.set_index("Status")
                )

                st.caption(
                    "Based on the project's configured "
                    "threshold rules."
                )

        # =================================
        # SYMPTOM ANALYSIS
        # =================================

        with right:
            with st.container(border=True):

                st.markdown("### 🩺 Symptom Analysis")

                symptoms = []

                for symptom_text in df["Symptoms"].dropna():

                    for symptom in str(
                        symptom_text
                    ).split(","):

                        symptom = symptom.strip()

                        if symptom and symptom.lower() != "none":
                            symptoms.append(symptom)

                if symptoms:

                    symptom_counts = (
                        pd.Series(symptoms)
                        .value_counts()
                        .head(8)
                    )

                    st.bar_chart(symptom_counts)

                else:

                    st.info(
                        "No symptoms recorded yet."
                    )

        # =================================
        # RECENT HEALTH RECORDS
        # =================================

        st.divider()

        st.markdown("## 🕒 Recent Health Records")

        recent_df = df[
            [
                "Record ID",
                "Patient Name",
                "Age",
                "Temperature",
                "Heart Rate",
                "Blood Pressure",
                "Symptoms",
                "Status"
            ]
        ].head(10).copy()

        recent_df["Status"] = recent_df["Status"].map(
            {
                True: "Needs Attention",
                False: "Within Configured Limits"
            }
        )

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Note: These indicators are for project monitoring "
            "and are not medical diagnoses. "
            "Seek professional medical advice for health concerns."
        )

    except sqlite3.Error as e:

        st.error(f"Database Error: {e}")

    except Exception as e:

        st.error(f"Dashboard Error: {e}")



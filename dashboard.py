
import streamlit as st
import pandas as pd
import sqlite3
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from streamlit_autorefresh import st_autorefresh

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="EnviroSense | Smart IoT Analytics",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB_PATH = Path(__file__).resolve().parent / "integrated_iot.db"


# ==================================================
# ADVANCED UI DESIGN
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 15% 5%, #142e43 0%, transparent 35%),
        linear-gradient(135deg, #080f1d, #0c1728 55%, #101e30);
    color: #edf4ff;
}

.block-container {
    max-width: 1550px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #0d1929;
    border-right: 1px solid #24374e;
}

[data-testid="stSidebar"] * {
    color: #e6f0ff;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #62e5d0;
}

.brand-sub {
    color: #8ca3bb;
    font-size: 11px;
    letter-spacing: 2px;
}

.hero {
    background: linear-gradient(115deg, #123b50, #116c70 55%, #243b70);
    padding: 30px;
    border-radius: 22px;
    border: 1px solid #327d85;
    box-shadow: 0 12px 35px #00000035;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #d2e8ed;
    margin: 0;
}

.eyebrow {
    color: #76e7d5;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.section-heading {
    font-size: 20px;
    font-weight: 700;
    color: #e9f3ff;
    margin-top: 25px;
    margin-bottom: 12px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172a40, #112033);
    border: 1px solid #2b465e;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 8px 25px #00000025;
}

div[data-testid="stMetricLabel"] {
    color: #9db4ce;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
    font-weight: 800;
}

div[data-testid="stMetricDelta"] {
    color: #68ddbd;
}

div[data-testid="stButton"] button {
    background: linear-gradient(90deg, #087f83, #16a69a);
    color: white;
    border: 1px solid #32b9aa;
    border-radius: 10px;
    font-weight: 700;
    min-height: 42px;
}

div[data-testid="stButton"] button:hover {
    border-color: #75f0d9;
    color: white;
}

.panel {
    background: #142338;
    border: 1px solid #2b4058;
    border-radius: 17px;
    padding: 18px;
    margin-bottom: 12px;
}

.small-label {
    color: #92a9c1;
    font-size: 12px;
}

.status-good {
    background: #103d35;
    border: 1px solid #25876e;
    color: #73e6b9;
    border-radius: 30px;
    padding: 7px 15px;
    font-size: 12px;
    font-weight: 700;
}

.status-warning {
    background: #49341a;
    border: 1px solid #a77830;
    color: #ffd48a;
    border-radius: 30px;
    padding: 7px 15px;
    font-size: 12px;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #748ba4;
    font-size: 12px;
    padding: 30px 0 5px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #2b4058;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# DATABASE
# ==================================================

def load_data():

    if not DB_PATH.exists():
        return pd.DataFrame()

    connection = sqlite3.connect(
        str(DB_PATH),
        timeout=10
    )

    try:
        data = pd.read_sql_query(
            """
            SELECT *
            FROM sensor_readings
            ORDER BY id DESC
            """,
            connection
        )
    finally:
        connection.close()

    return data


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">🌍 EnviroSense</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">SMART ENVIRONMENTAL INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Analytics",
            "Sensor History",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### Monitoring Settings")

    auto_refresh = st.toggle(
        "Automatic refresh",
        value=True
    )

    st.caption("Refresh interval: 5 seconds")

    if st.button("↻ Refresh Now", width="stretch"):
        st.rerun()

    st.divider()

    st.markdown("### Technology Stack")

    st.caption("🐍 Python")
    st.caption("📡 MQTT")
    st.caption("🐼 Pandas")
    st.caption("🗄️ SQLite")
    st.caption("📊 Streamlit + Plotly")


# ==================================================
# AUTOMATIC REFRESH CONTROL
# ==================================================

# The auto-refresh component above is always active.
# The toggle controls whether we show the auto-refresh
# indicator. To disable refreshing completely, move
# st_autorefresh into a conditional block.
# Automatic refresh control
if auto_refresh:
    st_autorefresh(
        interval=5000,
        key="enviro_refresh"
    )


# ==================================================
# LOAD DATABASE RECORDS
# ==================================================

try:
    df = load_data()
    database_error = None

except Exception as error:
    df = pd.DataFrame()
    database_error = str(error)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">IOT ENVIRONMENTAL INTELLIGENCE PLATFORM</div>
    <h1>Environmental Command Center</h1>
    <p>Real-time sensor insights, environmental analytics
    and intelligent monitoring.</p>
</div>
""", unsafe_allow_html=True)

if database_error:
    st.error(f"Database error: {database_error}")

elif df.empty:
    st.warning(
        "No sensor records available. Start the MQTT "
        "publisher and integrated IoT receiver."
    )

else:

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    chart_data = (
        df.dropna(subset=["timestamp"])
        .sort_values("timestamp")
        .copy()
    )

    latest = df.iloc[0]

    temperature = float(latest["temperature"])
    humidity = float(latest["humidity"])

    # ==================================================
    # OVERVIEW
    # ==================================================

    if page == "Overview":

        st.markdown(
            '<div class="section-heading">Environmental Overview</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "🌡️ Temperature",
            f"{temperature:.2f} °C"
        )

        c2.metric(
            "💧 Humidity",
            f"{humidity:.2f} %"
        )

        c3.metric(
            "📡 Total Readings",
            len(df)
        )

        c4.metric(
            "⚙️ Latest Status",
            str(latest["status"])
        )

        st.markdown(
            '<div class="section-heading">Sensor Health</div>',
            unsafe_allow_html=True
        )

        status = str(latest["status"])

        if status == "Normal":
            st.markdown(
                '<span class="status-good">● SENSOR STATUS NORMAL</span>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                '<span class="status-warning">● CHECK SENSOR READING</span>',
                unsafe_allow_html=True
            )

        st.markdown(
            '<div class="section-heading">Environmental Trends</div>',
            unsafe_allow_html=True
        )

        left, right = st.columns(2)

        with left:

            st.markdown("**Temperature History**")

            if not chart_data.empty:
                fig = px.area(
                    chart_data,
                    x="timestamp",
                    y="temperature",
                    color_discrete_sequence=["#21c6d6"]
                )

                fig.update_traces(
                    line=dict(width=3),
                    fillcolor="rgba(33,198,214,0.12)"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    margin=dict(l=10, r=10, t=20, b=10),
                    xaxis_title=None,
                    yaxis_title="Temperature °C"
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

        with right:

            st.markdown("**Humidity History**")

            if not chart_data.empty:
                fig = px.area(
                    chart_data,
                    x="timestamp",
                    y="humidity",
                    color_discrete_sequence=["#35d6a0"]
                )

                fig.update_traces(
                    line=dict(width=3),
                    fillcolor="rgba(53,214,160,0.12)"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    margin=dict(l=10, r=10, t=20, b=10),
                    xaxis_title=None,
                    yaxis_title="Humidity %"
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

        st.markdown(
            '<div class="section-heading">Recent Sensor Activity</div>',
            unsafe_allow_html=True
        )

        st.dataframe(
            df.head(10),
            hide_index=True,
            width="stretch"
        )


    # ==================================================
    # ANALYTICS
    # ==================================================

    elif page == "Analytics":

        st.subheader("📊 Advanced Environmental Analytics")

        c1, c2 = st.columns(2)

        with c1:

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=temperature,
                    title={"text": "Temperature °C"},
                    gauge={
                        "axis": {"range": [0, 50]},
                        "bar": {"color": "#21c6d6"},
                        "steps": [
                            {"range": [0, 20], "color": "#20394b"},
                            {"range": [20, 40], "color": "#145b59"},
                            {"range": [40, 50], "color": "#593e30"}
                        ]
                    }
                )
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                height=320
            )

            st.plotly_chart(fig, width="stretch")

        with c2:

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=humidity,
                    title={"text": "Humidity %"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#35d6a0"},
                        "steps": [
                            {"range": [0, 40], "color": "#20394b"},
                            {"range": [40, 80], "color": "#145b59"},
                            {"range": [80, 100], "color": "#593e30"}
                        ]
                    }
                )
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                height=320
            )

            st.plotly_chart(fig, width="stretch")

        st.subheader("Statistical Summary")

        summary = df[["temperature", "humidity"]].describe().round(2)

        st.dataframe(
            summary,
            width="stretch"
        )


    # ==================================================
    # SENSOR HISTORY
    # ==================================================

    elif page == "Sensor History":

        st.subheader("📋 Complete Sensor History")

        search = st.text_input(
            "Search by status",
            placeholder="Example: Normal"
        )

        filtered = df.copy()

        if search:
            filtered = filtered[
                filtered["status"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.write(f"Records found: **{len(filtered)}**")

        st.dataframe(
            filtered,
            hide_index=True,
            width="stretch"
        )

        csv = filtered.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download CSV Report",
            data=csv,
            file_name="environmental_sensor_report.csv",
            mime="text/csv"
        )


    # ==================================================
    # ABOUT
    # ==================================================

    elif page == "About Project":

        st.subheader("🌍 About EnviroSense")

        st.write(
            "EnviroSense is an IoT-based Environmental Monitoring "
            "and Data Analytics System built using Python."
        )

        st.markdown("### Project Architecture")

        st.code(
            "Sensor Simulation\n"
            "       ↓\n"
            "MQTT Publisher\n"
            "       ↓\n"
            "MQTT Broker\n"
            "       ↓\n"
            "MQTT Subscriber\n"
            "       ↓\n"
            "Python + Pandas ETL\n"
            "       ↓\n"
            "SQLite Database\n"
            "       ↓\n"
            "Streamlit Dashboard"
        )

        st.markdown("### Main Features")

        st.markdown("""
        - Sensor data simulation
        - MQTT communication
        - Data extraction and transformation
        - Database storage
        - Environmental trend analysis
        - Interactive monitoring dashboard
        - CSV report export
        """)


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    ENVIROSENSE • SMART ENVIRONMENTAL INTELLIGENCE
    <br>Built with Python | MQTT | Pandas | SQLite | Streamlit
</div>
""", unsafe_allow_html=True)

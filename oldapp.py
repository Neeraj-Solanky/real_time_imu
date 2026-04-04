import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px
import time

# -------------------------------
# DATABASE CONNECTION FUNCTION
# -------------------------------
def get_connection():
    return psycopg2.connect(
        dbname="imu",
        user="postgres",
        password="Neeraj@1503",
        host="localhost",
        port="5432"
    )

# -------------------------------
# FETCH DATA FROM DATABASE
# -------------------------------
@st.cache_data(ttl=2)
def get_data():
    conn = get_connection()
    query = """
        SELECT * FROM imu_data
        ORDER BY timestamp DESC
        LIMIT 500;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# -------------------------------
# STREAMLIT UI
# -------------------------------
st.set_page_config(page_title="IMU Dashboard", layout="wide")

st.title("📡 Real-Time IMU Data Dashboard")

# Sidebar controls
st.sidebar.header("Controls")

axis = st.sidebar.multiselect(
    "Select Axis",
    ["ax", "ay", "az"],
    default=["ax", "ay", "az"]
)

refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 10, 2)

# Placeholder for live updates
placeholder = st.empty()

# -------------------------------
# LIVE LOOP
# -------------------------------
while True:
    df = get_data()

    if df.empty:
        st.warning("No data found in database")
        break

    # Convert timestamp
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Sort for proper plotting
    df = df.sort_values(by="timestamp")

    with placeholder.container():

        # -------------------------------
        # METRICS
        # -------------------------------
        col1, col2, col3 = st.columns(3)

        col1.metric("Latest Ax", round(df['ax'].iloc[-1], 2))
        col2.metric("Latest Ay", round(df['ay'].iloc[-1], 2))
        col3.metric("Latest Az", round(df['az'].iloc[-1], 2))

        # -------------------------------
        # LINE CHART
        # -------------------------------
        fig = px.line(
            df,
            x="timestamp",
            y=axis,
            title="Acceleration Over Time"
        )

        st.plotly_chart(fig, use_container_width=True)

        # -------------------------------
        # 3D VISUALIZATION
        # -------------------------------
        st.subheader("3D Motion Visualization")

        fig3d = px.scatter_3d(
            df,
            x="ax",
            y="ay",
            z="az",
            color="az"
        )

        st.plotly_chart(fig3d, use_container_width=True)

        # -------------------------------
        # ANOMALY DETECTION
        # -------------------------------
        st.subheader("Anomaly Detection")

        df['anomaly'] = (df['ax'].abs() > 8) | (df['ay'].abs() > 8) | (df['az'].abs() > 8)

        anomalies = df[df['anomaly']]

        if not anomalies.empty:
            st.warning(f"{len(anomalies)} anomalies detected!")
            st.dataframe(anomalies.tail(10))
        else:
            st.success("No anomalies detected")

    time.sleep(refresh_rate)

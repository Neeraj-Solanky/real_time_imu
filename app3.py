import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px
import time
import os

# -------------------------------
# CONFIG
# -------------------------------
st.set_page_config(page_title="Dynamic IMU Dashboard", layout="wide")
st.title("📡 Dynamic IMU Data Dashboard")

# -------------------------------
# DATABASE CONNECTION
# -------------------------------
def get_connection():
    return psycopg2.connect(
        dbname="imu",
        user="postgres",
        password=os.getenv("DB_PASSWORD"),
        host="localhost",
        port="5432"
    )

# -------------------------------
# FETCH DATA
# -------------------------------
@st.cache_data(ttl=2)
def get_data():
    conn = get_connection()

    query = """
        SELECT * FROM imu_table
        ORDER BY time_new DESC
        LIMIT 500;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df

# -------------------------------
# LOAD DATA
# -------------------------------
df = get_data()

if df.empty:
    st.warning("⚠️ No data found in database")
    st.stop()

# -------------------------------
# AUTO DETECT COLUMNS
# -------------------------------
columns = df.columns.tolist()

# Detect time column automatically
time_col = None
for col in columns:
    if "time" in col.lower():
        time_col = col
        break

# Convert time column
if time_col:
    df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
    df = df.sort_values(by=time_col)

# Detect numeric columns
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

# -------------------------------
# SIDEBAR CONTROLS
# -------------------------------
st.sidebar.header("⚙️ Controls")

selected_cols = st.sidebar.multiselect(
    "Select Columns to Plot",
    numeric_cols,
    default=numeric_cols[:3] if len(numeric_cols) >= 3 else numeric_cols
)

refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 10, 2)

# -------------------------------
# LIVE STATUS
# -------------------------------
st.success("🟢 Live Data Streaming")

# -------------------------------
# METRICS (DYNAMIC)
# -------------------------------
st.subheader("📊 Latest Values")

metric_cols = st.columns(min(4, len(selected_cols)))

for i, col in enumerate(selected_cols[:4]):
    value = df[col].iloc[-1]
    metric_cols[i].metric(col, round(value, 3))

# -------------------------------
# DATA RATE
# -------------------------------
if time_col:
    time_diff = (df[time_col].iloc[-1] - df[time_col].iloc[0]).total_seconds()
    rate = len(df) / time_diff if time_diff > 0 else 0
    st.metric("Data Rate (pts/sec)", round(rate, 2))

# -------------------------------
# LINE CHART
# -------------------------------
st.subheader("📈 Time Series Visualization")

if time_col and selected_cols:
    fig = px.line(
        df,
        x=time_col,
        y=selected_cols
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No valid time or numeric columns found")

# -------------------------------
# 3D VISUALIZATION (AUTO)
# -------------------------------
st.subheader("🌐 3D Visualization")

if len(selected_cols) >= 3:
    fig3d = px.scatter_3d(
        df,
        x=selected_cols[0],
        y=selected_cols[1],
        z=selected_cols[2],
        color=selected_cols[2]
    )
    st.plotly_chart(fig3d, use_container_width=True)

# -------------------------------
# ANOMALY DETECTION (DYNAMIC)
# -------------------------------
st.subheader("⚠️ Anomaly Detection")

if selected_cols:
    mean = df[selected_cols].mean()
    std = df[selected_cols].std()

    df['anomaly'] = False

    for col in selected_cols:
        df['anomaly'] |= abs(df[col] - mean[col]) > 3 * std[col]

    anomalies = df[df['anomaly']]

    if not anomalies.empty:
        st.warning(f"🚨 {len(anomalies)} anomalies detected")
        st.dataframe(anomalies.tail(10))
    else:
        st.success("✅ No anomalies detected")

# -------------------------------
# DOWNLOAD BUTTON
# -------------------------------
st.download_button(
    "⬇️ Download Data",
    df.to_csv(index=False),
    file_name="imu_data.csv"
)

# -------------------------------
# AUTO REFRESH
# -------------------------------
time.sleep(refresh_rate)
st.rerun()
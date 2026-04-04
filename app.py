import streamlit as st
import time
import pandas as pd
from data_loader import get_data
from preprocess import preprocess_data
from visualization import plot_line_chart, plot_3d
from anomaly import detect_anomalies

# -------------------------------
# CONFIG
# -------------------------------
st.set_page_config(page_title="Dynamic IMU Dashboard", layout="wide")
st.title("📡 Modular IMU Dashboard")

# -------------------------------
# LOAD DATA
# -------------------------------
df = get_data()

if df.empty:
    st.warning("No data found")
    st.stop()

# -------------------------------
# PREPROCESS
# -------------------------------
df, time_col, numeric_cols = preprocess_data(df)

# -------------------------------
# SIDEBAR
# -------------------------------
selected_cols = st.sidebar.multiselect(
    "Select Columns",
    numeric_cols,
    default=numeric_cols[:3]
)

refresh_rate = st.sidebar.slider("Refresh Rate", 1, 10, 2)

# -------------------------------
# METRICS
# -------------------------------
st.subheader("📊 Latest Values")

cols = st.columns(min(4, len(selected_cols)))

for i, col in enumerate(selected_cols[:4]):
    cols[i].metric(col, round(df[col].iloc[-1], 3))

# -------------------------------
# CHARTS
# -------------------------------
st.subheader("📈 Time Series")
plot_line_chart(df, time_col, selected_cols)

st.subheader("🌐 3D View")
plot_3d(df, selected_cols)

# -------------------------------
# ANOMALY
# -------------------------------
st.subheader("⚠️ Anomaly Detection")

anomalies = detect_anomalies(df, selected_cols)

if not anomalies.empty:
    st.warning(f"{len(anomalies)} anomalies detected")
    st.dataframe(anomalies.tail(10))
else:
    st.success("No anomalies")

# -------------------------------
# DOWNLOAD
# -------------------------------
st.download_button("Download", df.to_csv(index=False))

# -------------------------------
# AUTO REFRESH
# -------------------------------
time.sleep(refresh_rate)
st.rerun()
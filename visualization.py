import plotly.express as px
import streamlit as st

def plot_line_chart(df, time_col, selected_cols):
    if time_col and selected_cols:
        fig = px.line(df, x=time_col, y=selected_cols)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No valid columns")

def plot_3d(df, selected_cols):
    if len(selected_cols) >= 3:
        fig = px.scatter_3d(
            df,
            x=selected_cols[0],
            y=selected_cols[1],
            z=selected_cols[2],
            color=selected_cols[2]
        )
        st.plotly_chart(fig, use_container_width=True)
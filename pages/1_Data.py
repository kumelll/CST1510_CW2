import streamlit as st
from app_model.db import db_connect
from app_model.records import read_all_data

st.set_page_config(page_title="Data Dashboard", layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please log in to view this page.")
    st.stop()

st.title("COVID-19 Data Dashboard")

conn = db_connect()
df = read_all_data(conn).dropna(subset=["continent"])

continents = sorted(df["continent"].unique().tolist())
selected = st.sidebar.multiselect("Continent", continents, default=continents)

filtered_df = df[df["continent"].isin(selected)]

col1, col2, col3 = st.columns(3)
col1.metric("Total Records", len(filtered_df))
col2.metric("Total Cases", int(filtered_df["cases"].sum()))
col3.metric("Total Deaths", int(filtered_df["deaths"].sum()))

with st.expander("Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    st.subheader("Total Cases by Continent")
    st.bar_chart(filtered_df.groupby("continent")["cases"].sum().sort_values(ascending=False))

with c2:
    st.subheader("Total Deaths by Continent")
    st.bar_chart(filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False))

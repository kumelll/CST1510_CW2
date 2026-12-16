import streamlit as st
from app_model.db import db_connect
from app_model.schema import create_user_tables
from app_model.users import register_user, login_user

st.set_page_config(page_title="Login", layout="centered")

conn = db_connect()
create_user_tables(conn)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.title("User Authentication")

tab1, tab2 = st.tabs(["User Registration", "Login"])

with tab1:
    with st.form("register_form"):
        reg_user = st.text_input("Username")
        reg_pass = st.text_input("Password", type="password")
        if st.form_submit_button("Register"):
            ok, msg = register_user(conn, reg_user, reg_pass)
            if ok:
                st.success(msg)
            else:
                st.error(msg)

with tab2:
    with st.form("login_form"):
        log_user = st.text_input("Username")
        log_pass = st.text_input("Password", type="password")
        if st.form_submit_button("Login"):
            ok, msg = login_user(conn, log_user, log_pass)
            if ok:
                st.session_state.logged_in = True
                st.success(msg)
            else:
                st.error(msg)

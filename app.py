import streamlit as st
from auth import register_user, login_user
from client import client_page
from support import support_page
import db

st.title("Client Query Management System")

menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

if "role" not in st.session_state:
    st.session_state.role = None

if menu == "Register":
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Client", "Support"])

    if st.button("Register"):
        if register_user(username, password, role):
            st.success("Registration successful")
        else:
            st.error("User already exists")

if menu == "Login":
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        result = login_user(username, password)
        if result:
            st.session_state.role = result[0]
            st.success(f"Logged in as {result[0]}")
        else:
            st.error("Invalid credentials")

if st.session_state.role == "Client":
    client_page()

if st.session_state.role == "Support":
    support_page()

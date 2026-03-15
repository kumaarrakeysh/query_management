import streamlit as st
from utils import hash_password
from db_config import get_connection

st.title("Login")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND hashed_password=%s",
        (username, hash_password(password))
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        st.session_state.logged_in = True
        st.session_state.role = user["role"]

        # ROLE BASED REDIRECTING
        if user["role"] == "Client":
            st.switch_page("pages/3_Client_Dashboard.py")
        elif user["role"] == "Support":
            st.switch_page("pages/4_Support_Dashboard.py")
    else:
        st.error("Invalid Credentials")
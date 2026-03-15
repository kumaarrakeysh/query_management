import streamlit as st
from datetime import datetime
from utils import generate_query_id
from db_config import get_connection

st.title("Client Dashboard")

if not st.session_state.get("logged_in"):
    st.warning("Please login first")
    st.stop()

if st.session_state.get("role") != "Client":
    st.error("Access Denied")
    st.stop()

st.sidebar.title("Navigation")

if st.session_state.role == "Client":
    if st.sidebar.button("Client Dashboard"):
        st.switch_page("pages/3_Client_Dashboard.py")

elif st.session_state.role == "Support":
    if st.sidebar.button("Support Dashboard"):
        st.switch_page("pages/4_Support_Dashboard.py")

if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.switch_page("app.py")

st.subheader("Submit Query")

email = st.text_input("Email")
mobile = st.text_input("Mobile")
heading = st.text_input("Query Heading")
desc = st.text_area("Description")

if st.button("Submit"):
    query_id = generate_query_id()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO queries
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        query_id,
        email,
        mobile,
        heading,
        desc,
        "Open",
        datetime.now(),
        None
    ))

    conn.commit()
    conn.close()

    st.success(f"Query {query_id} Submitted Successfully")
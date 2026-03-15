import streamlit as st
from utils import fetch_queries
from db_config import get_connection
from datetime import datetime

st.title("Support Dashboard")

if not st.session_state.get("logged_in"):
    st.warning("Please login first")
    st.stop()

if st.session_state.get("role") != "Support":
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

df = fetch_queries()


col1, col2, col3 = st.columns(3)

col1.metric("Total Queries", len(df))
col2.metric("Open", len(df[df["status"]=="Open"]))
col3.metric("Closed", len(df[df["status"]=="Closed"]))

st.divider()

status_filter = st.selectbox("Filter by Status", ["All", "Open", "Closed"])

search = st.text_input("Search by Email or Heading")

filtered_df = df.copy()

if status_filter != "All":
    filtered_df = filtered_df[filtered_df["status"] == status_filter]

if search:
    filtered_df = filtered_df[
        filtered_df["client_email"].str.contains(search, case=False) |
        filtered_df["query_heading"].str.contains(search, case=False)
    ]

st.dataframe(filtered_df, use_container_width=True)

st.subheader("Resolution Time Trend")

st.line_chart(
    df.groupby(df["date_raised"].dt.date)["resolution_days"].mean()
)

open_df = df[df["status"]=="Open"]

if not open_df.empty:
    qid = st.selectbox("Select Query to Close", open_df["query_id"])

    if st.button("Close Query"):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE queries
            SET status='Closed', date_closed=%s
            WHERE query_id=%s
        """, (datetime.now(), qid))

        conn.commit()
        conn.close()

        st.success("Query Closed")
        st.rerun()
import streamlit as st
from utils import hash_password
from db_config import get_connection

st.title("Register")

username = st.text_input("Username")
password = st.text_input("Password", type="password")
role = st.selectbox("Role", ["Client", "Support"])

if st.button("Register"):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users VALUES (%s,%s,%s)",
            (username, hash_password(password), role)
        )
        conn.commit()
        st.success("Registration Successful")
    except:
        st.error("Username Exists")
    conn.close()
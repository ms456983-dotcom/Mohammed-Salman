import streamlit as st
from datetime import datetime
from db import cursor, conn

def client_page():
    st.header("Client Query Submission")

    email = st.text_input("Email ID")
    mobile = st.text_input("Mobile Number")
    heading = st.text_input("Query Heading")
    description = st.text_area("Query Description")

    if st.button("Submit Query"):
        cursor.execute("""
        INSERT INTO queries
        (mail_id, mobile_number, query_heading, query_description, status, query_created_time, query_closed_time)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            email,
            mobile,
            heading,
            description,
            "Open",
            datetime.now(),
            None
        ))
        conn.commit()
        st.success("Query submitted successfully")

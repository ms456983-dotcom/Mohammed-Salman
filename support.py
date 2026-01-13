import streamlit as st
import pandas as pd
from datetime import datetime
from db import conn, cursor

def support_page():
    st.header("Support Team Dashboard")

    df = pd.read_sql("SELECT * FROM queries", conn)
    st.dataframe(df)

    query_id = st.number_input("Enter Query ID to Close", min_value=1, step=1)

    if st.button("Close Query"):
        cursor.execute("""
        UPDATE queries
        SET status=%s, query_closed_time=%s
        WHERE query_id=%s
        """, ("Closed", datetime.now(), query_id))
        conn.commit()
        st.success("Query closed successfully")

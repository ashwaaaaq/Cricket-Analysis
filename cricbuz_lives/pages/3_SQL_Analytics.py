import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.title("🧮 SQL Analytics")

conn = get_connection()

st.markdown("### 🔍 Run Predefined Queries")

# 🎯 BUTTON 1
if st.button("Top Run Scorers"):
    query = """
    SELECT name, runs
    FROM players
    ORDER BY runs DESC
    LIMIT 5
    """
    df = pd.read_sql(query, conn)
    st.dataframe(df)

# 🎯 BUTTON 2
if st.button("Players by Role"):
    query = """
    SELECT role, COUNT(*) as total
    FROM players
    GROUP BY role
    """
    df = pd.read_sql(query, conn)
    st.dataframe(df)

# 🎯 BUTTON 3
if st.button("Team Total Runs"):
    query = """
    SELECT team, SUM(runs) as total_runs
    FROM players
    GROUP BY team
    ORDER BY total_runs DESC
    """
    df = pd.read_sql(query, conn)
    st.dataframe(df)

# OPTIONAL MANUAL QUERY
st.markdown("---")
st.markdown("### ✍️ Custom Query")

query = st.text_area("Write SQL Query")

if st.button("Run Custom Query"):
    try:
        df = pd.read_sql(query, conn)
        st.dataframe(df)
    except Exception as e:
        st.error(str(e))
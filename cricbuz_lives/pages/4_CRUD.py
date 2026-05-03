import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.set_page_config(layout="wide")
st.title("🗂️ Player Management")

conn = get_connection()
cursor = conn.cursor()

df = pd.read_sql("SELECT * FROM players", conn)

# ADD
st.subheader("➕ Add Player")

c1, c2 = st.columns(2)

with c1:
    name = st.text_input("Name", key="add_name")
    team = st.text_input("Team", key="add_team")

with c2:
    role = st.selectbox(
        "Role",
        ["Batsman", "Bowler", "All-rounder", "Wicketkeeper"],
        key="add_role"
    )
    runs = st.number_input("Runs", min_value=0, key="add_runs")
    wickets = st.number_input("Wickets", min_value=0, key="add_wickets")

if st.button("Add Player"):
    if name and team:
        cursor.execute(
            "INSERT INTO players (name, team, role, runs, wickets) VALUES (?, ?, ?, ?, ?)",
            (name, team, role, runs, wickets)
        )
        conn.commit()
        st.success("Added")
        st.rerun()
    else:
        st.warning("Fill all fields")

# VIEW
st.subheader("📊 Players")

if df.empty:
    st.warning("No data")
else:
    st.dataframe(df, width="stretch")

# UPDATE
st.subheader("✏️ Update Player")

if not df.empty:
    selected_id = st.selectbox("Player ID", df["id"], key="update_id")
    row = df[df["id"] == selected_id].iloc[0]

    c1, c2 = st.columns(2)

    with c1:
        new_name = st.text_input("Name", row["name"], key="update_name")
        new_team = st.text_input("Team", row["team"], key="update_team")

    with c2:
        roles = ["Batsman", "Bowler", "All-rounder", "Wicketkeeper"]
        new_role = st.selectbox(
            "Role",
            roles,
            index=roles.index(row["role"]),
            key="update_role"
        )
        new_runs = st.number_input("Runs", value=int(row["runs"]), key="update_runs")
        new_wickets = st.number_input("Wickets", value=int(row["wickets"]), key="update_wickets")

    if st.button("Update Player"):
        cursor.execute(
            "UPDATE players SET name=?, team=?, role=?, runs=?, wickets=? WHERE id=?",
            (new_name, new_team, new_role, new_runs, new_wickets, selected_id)
        )
        conn.commit()
        st.success("Updated")
        st.rerun()

# DELETE
st.subheader("❌ Delete Player")

if not df.empty:
    delete_id = st.selectbox("Delete Player ID", df["id"], key="delete_id")

    if st.button("Delete Player"):
        cursor.execute("DELETE FROM players WHERE id=?", (delete_id,))
        conn.commit()
        st.success("Deleted")
        st.rerun()
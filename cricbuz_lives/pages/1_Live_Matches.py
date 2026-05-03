import streamlit as st
import pandas as pd

from utils.api_fetch import get_live_matches
from utils.excel_loader import load_all_matches

st.set_page_config(layout="wide")

st.title("🏏 Live Matches Dashboard")


matches = get_live_matches()


if matches:
    st.success("🔥 Live Matches")

    for match in matches:
        st.subheader(f"{match['team1']} 🆚 {match['team2']}")
        st.write(f"📊 Status: {match['status']}")
        st.write(f"🏏 Score: {match['score']}")
        st.markdown("---")

#If no live matches, show recent matches from Excel
else:
    st.warning("🚫 No Live Matches Right Now")

    st.markdown("## 🏏 Recent Cricket Matches")

    df = load_all_matches()

    if df is not None and not df.empty:

        # ✅ FORMAT FILTER
        if 'format' in df.columns:
            format_filter = st.selectbox(
                "Select Match Type",
                ["All"] + sorted(df['format'].dropna().unique().tolist())
            )

            if format_filter != "All":
                df = df[df['format'] == format_filter]

        # ✅ TEAM FILTER
        teams = st.selectbox(
            "Select Team",
            ["All"] + sorted(
                pd.concat([df['team1'], df['team2']]).dropna().unique().tolist()
            )
        )

        if teams != "All":
            df = df[(df['team1'] == teams) | (df['team2'] == teams)]

        # ✅ CLEAN DISPLAY (REMOVE TIME)
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'], errors='coerce').dt.date

        # ✅ SHOW TABLE
        st.dataframe(df, width="stretch")

#Match Highlights
        st.markdown("### 📌 Match Highlights")

        for _, row in df.head(10).iterrows():

            st.subheader(f"{row.get('team1', '')} 🆚 {row.get('team2', '')}")

            if 'format' in df.columns:
                st.write(f"🏏 Match Type: {row.get('format', '')}")

            if 'venue' in df.columns:
                st.write(f"📍 Venue: {row.get('venue', '')}")

            if 'result' in df.columns:
                st.write(f"🏆 Result: {row.get('result', '')}")

            if 'date' in df.columns:
                st.write(f"📅 Date: {row.get('date', '')}")

            st.markdown("---")

    else:
        st.error("❌ No match data found")
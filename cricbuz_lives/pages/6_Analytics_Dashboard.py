import streamlit as st
import pandas as pd
from utils.excel_loader import load_all_matches

st.set_page_config(layout="wide")

#ui
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
}
.kpi {
    padding: 16px;
    border-radius: 10px;
    background: #111827;
    text-align: center;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.3);
}
.kpi h3 {
    margin: 0;
    font-size: 14px;
    color: #9ca3af;
}
.kpi p {
    margin: 0;
    font-size: 26px;
    font-weight: bold;
    color: white;
}
.section-title {
    font-size: 18px;
    font-weight: 600;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)


st.markdown("## 🏏 Cricket Insights")

df = load_all_matches()


if df is None or df.empty:
    st.error("❌ Data not available")
    st.stop()


required_cols = ["team1", "team2", "winner"]

for col in required_cols:
    if col not in df.columns:
        st.error(f"Missing column: {col}")
        st.stop()


teams = st.selectbox(
    "",
    ["All Teams"] + sorted(
        pd.concat([df['team1'], df['team2']]).dropna().unique().tolist()
    )
)

if teams != "All Teams":
    df = df[(df['team1'] == teams) | (df['team2'] == teams)]


total_matches = len(df)
total_teams = len(pd.concat([df['team1'], df['team2']]).unique())
completed = len(df[df['winner'] != "No Result"])

c1, c2, c3 = st.columns(3)

c1.markdown(f"<div class='kpi'><h3>Matches</h3><p>{total_matches}</p></div>", unsafe_allow_html=True)
c2.markdown(f"<div class='kpi'><h3>Teams</h3><p>{total_teams}</p></div>", unsafe_allow_html=True)
c3.markdown(f"<div class='kpi'><h3>Completed</h3><p>{completed}</p></div>", unsafe_allow_html=True)



# Safe team extraction
all_teams = pd.concat([
    df.get('team1', pd.Series(dtype=str)),
    df.get('team2', pd.Series(dtype=str))
]).dropna()

# Win counts
win_counts = df[df['winner'] != "No Result"]['winner'].value_counts()

# Match counts
match_counts = all_teams.value_counts()

# Combine
win_df = pd.DataFrame({
    "Matches": match_counts,
    "Wins": win_counts
}).fillna(0)

# Avoid divide by zero
win_df["Win %"] = (win_df["Wins"] / win_df["Matches"].replace(0, 1)) * 100

win_df = win_df.sort_values(by="Win %", ascending=False)
st.dataframe(win_df.head(10).round(2), width="stretch")


st.markdown("<div class='section-title'>Insights</div>", unsafe_allow_html=True)

if not win_df.empty:

    best_team = win_df["Win %"].idxmax()
    worst_team = win_df["Win %"].idxmin()
    most_matches = win_df["Matches"].idxmax()

    st.success(f"🏆 {best_team} is the most consistent team (highest win %)")

    st.info(f"📉 {worst_team} has the lowest performance based on win %")

    st.write(f"📊 {most_matches} has played the most matches")

else:
    st.warning("Not enough data for insights")


st.markdown("<div class='section-title'>Head to Head</div>", unsafe_allow_html=True)

team_list = sorted(pd.concat([df['team1'], df['team2']]).unique())

col1, col2 = st.columns(2)
team_a = col1.selectbox("Team A", team_list)
team_b = col2.selectbox("Team B", team_list)

if team_a != team_b:
    h2h = df[
        ((df['team1'] == team_a) & (df['team2'] == team_b)) |
        ((df['team1'] == team_b) & (df['team2'] == team_a))
    ]

    wins = h2h['winner'].value_counts()

    st.write(f"Matches Played: {len(h2h)}")
    st.write(f"{team_a}: {wins.get(team_a, 0)} wins")
    st.write(f"{team_b}: {wins.get(team_b, 0)} wins")


st.markdown("<div class='section-title'>Recent Matches</div>", unsafe_allow_html=True)

if 'date' in df.columns:
    df_sorted = df.sort_values(by='date', ascending=False)
    st.dataframe(df_sorted.head(8), width="stretch")


st.markdown("<div class='section-title'>Summary</div>", unsafe_allow_html=True)

st.write("""
- This dashboard analyzes IPL match data to identify team performance.
- Win percentage helps evaluate consistency across teams.
- Head-to-head analysis provides matchup insights.
- Data is structured for future expansion into international formats.
""")
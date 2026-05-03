import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.db_connection import get_connection

st.set_page_config(layout="wide")

# =========================
# 🎨 PREMIUM KPI STYLE
# =========================
st.markdown("""
<style>
.kpi-card {
    padding: 18px;
    border-radius: 12px;
    background: linear-gradient(145deg, #111827, #1f2937);
    text-align: center;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
}
.kpi-title {
    color: #9ca3af;
    font-size: 14px;
}
.kpi-value {
    font-size: 28px;
    font-weight: bold;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# =========================
# 🔄 LOAD FRESH DATA (FIXES MALINGA ISSUE)
# =========================
conn = get_connection()
df = pd.read_sql("SELECT * FROM players", conn)

if df.empty:
    st.warning("No player data")
    st.stop()

# =========================
# 🎨 TEAM COLORS
# =========================
team_colors = {
    "SRH": "#FF8C00",
    "RCB": "#A50044",
    "RR": "#FF69B4",
    "CSK": "#FFD700",
    "DC": "#00BFFF",
    "GT": "#1E3A8A",
    "MI": "#1E40AF",
    "LSG": "#8B4513",
    "PBKS": "#FF0000",
    "KKR": "#800080"
}

def get_color(team):
    return team_colors.get(str(team).upper(), "#3B82F6")

# =========================
# 🧾 HEADER
# =========================
st.markdown("## 📊 Overall Player Performance")

# =========================
# 💎 KPI CARDS (PREMIUM)
# =========================
c1, c2, c3 = st.columns(3)

c1.markdown(f"""
<div class="kpi-card">
<div class="kpi-title">Total Players</div>
<div class="kpi-value">{len(df)}</div>
</div>
""", unsafe_allow_html=True)

c2.markdown(f"""
<div class="kpi-card">
<div class="kpi-title">Total Runs</div>
<div class="kpi-value">{int(df['runs'].sum())}</div>
</div>
""", unsafe_allow_html=True)

c3.markdown(f"""
<div class="kpi-card">
<div class="kpi-title">Total Wickets</div>
<div class="kpi-value">{int(df['wickets'].sum())}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# =========================
# 📊 SIDE BY SIDE GRAPHS
# =========================
col1, col2 = st.columns(2)

# ===== BATTERS =====
with col1:
    st.markdown("### 🏏 Top Batters")

    top_batters = df.sort_values(by="runs", ascending=False).head(6)
    colors = [get_color(t) for t in top_batters["team"]]

    fig, ax = plt.subplots(figsize=(6,4))
    bars = ax.bar(top_batters["name"], top_batters["runs"], color=colors)

    ax.set_title("Runs")
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(axis='x', rotation=25)

    for bar in bars:
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+5,
                int(bar.get_height()), ha='center')

    st.pyplot(fig)

# ===== BOWLERS =====
with col2:
    st.markdown("### 🎯 Top Bowlers")

    top_bowlers = df.sort_values(by="wickets", ascending=False).head(6)
    colors2 = [get_color(t) for t in top_bowlers["team"]]

    fig2, ax2 = plt.subplots(figsize=(6,4))
    bars2 = ax2.bar(top_bowlers["name"], top_bowlers["wickets"], color=colors2)

    ax2.set_title("Wickets")
    ax2.spines[['top','right','left']].set_visible(False)
    ax2.tick_params(axis='x', rotation=25)

    for bar in bars2:
        ax2.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 0.5,
        int(bar.get_height()),
        ha='center',
        fontsize=10,
        color="white"
    )

    st.pyplot(fig2)

# =========================
# 🧠 SMART INSIGHTS
# =========================
st.markdown("### 🧠 Insights")

top_run = df.loc[df['runs'].idxmax()]
top_wicket = df.loc[df['wickets'].idxmax()]

st.success(f"🔥 {top_run['name']} is leading with {top_run['runs']} runs")
st.info(f"🎯 {top_wicket['name']} leads with {top_wicket['wickets']} wickets")
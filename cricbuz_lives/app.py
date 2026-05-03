import streamlit as st

st.set_page_config(page_title="Cricket Analytics Dashboard", layout="wide")

# =========================
# 🎨 CUSTOM STYLE
# =========================
st.markdown("""
<style>
.hero {
    padding: 30px;
    border-radius: 14px;
    background: linear-gradient(135deg, #111827, #1f2937);
    margin-bottom: 20px;
}
.hero h1 {
    font-size: 38px;
    margin-bottom: 10px;
}
.hero p {
    color: #9ca3af;
    font-size: 16px;
}

.feature-card {
    padding: 18px;
    border-radius: 12px;
    background: #111827;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
    text-align: center;
}
.feature-title {
    font-size: 16px;
    margin-top: 8px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# 🧾 HERO SECTION
# =========================
st.markdown("""
<div class="hero">
<h1>🏏 Cricbuzz LiveStats Dashboard</h1>
<p>
An interactive cricket analytics platform designed to track match performance,
analyze player statistics, and generate meaningful insights from IPL data.
</p>
</div>
""", unsafe_allow_html=True)

# =========================
# 📌 INTRO
# =========================
st.markdown("### 👋 Welcome")

st.write("""
This dashboard provides a centralized platform to explore cricket data with clarity and efficiency.

It enables users to:
- Monitor live match updates  
- Analyze player performance  
- Perform SQL-based data exploration  
- Manage player records  
- Generate team-level insights  

Use the sidebar to navigate through different modules.
""")

st.markdown("---")

# =========================
# 🚀 FEATURES GRID
# =========================
st.markdown("### 🚀 Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        📺<div class="feature-title">Live Matches</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        📊<div class="feature-title">Player Statistics</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        🧮<div class="feature-title">SQL Analytics</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        🔄<div class="feature-title">CRUD Operations</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        📈<div class="feature-title">Team Analytics</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# =========================
# 👉 NAVIGATION NOTE
# =========================
st.info("👉 Use the sidebar to explore different sections of the dashboard.")
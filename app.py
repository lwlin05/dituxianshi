import streamlit as st

st.set_page_config(page_title="无人机智能化应用", layout="wide")

# 侧边导航
with st.sidebar:
    st.markdown("### 🧭 导航")
    page = st.radio(
        "功能页面",
        ["🗺️ 航线规划", "📡 飞行监控"],
        index=0
    )

if page == "🗺️ 航线规划":
    from pages import 航线规划
    航线规划.run()
elif page == "📡 飞行监控":
    from pages import 飞行监控
    飞行监控.run()
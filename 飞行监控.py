import streamlit as st
import time
import pandas as pd
from datetime import datetime

def run():
    st.title("📡 飞行监控 - 无人机心跳包")

    # 心跳配置
    INTERVAL = 1
    TIMEOUT = 3

    # 初始化session
    if "heartbeat" not in st.session_state:
        st.session_state.heartbeat = []
    if "last_recv" not in st.session_state:
        st.session_state.last_recv = time.time()
    if "seq" not in st.session_state:
        st.session_state.seq = 0
    if "running" not in st.session_state:
        st.session_state.running = True

    # 自动心跳逻辑
    if st.session_state.running:
        st.session_state.seq += 1
        now = time.time()
        st.session_state.last_recv = now
        st.session_state.heartbeat.append({
            "序号": st.session_state.seq,
            "时间": datetime.fromtimestamp(now).strftime("%H:%M:%S")
        })
        if len(st.session_state.heartbeat) > 50:
            st.session_state.heartbeat.pop(0)

    # 超时检测
    dt = time.time() - st.session_state.last_recv
    if dt > TIMEOUT:
        st.error(f"⚠️ 连接超时！已 {dt:.1f} 秒未收到心跳")
    else:
        st.success(f"✅ 心跳正常 | 上次心跳 {dt:.1f} 秒前")

    # 数据表格
    st.subheader("📋 心跳包数据列表")
    df = pd.DataFrame(st.session_state.heartbeat)
    st.dataframe(df, use_container_width=True)

    # 折线图
    st.subheader("📈 心跳序号趋势图")
    if not df.empty:
        st.line_chart(df, x="时间", y="序号", use_container_width=True)

    # 控制按钮
    col1, col2 = st.columns(2)
    with col1:
        if st.button("开始心跳"):
            st.session_state.running = True
    with col2:
        if st.button("停止心跳"):
            st.session_state.running = False

    # 每秒刷新
    if st.session_state.running:
        time.sleep(INTERVAL)
        st.rerun()
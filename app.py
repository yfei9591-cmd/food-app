import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="飲食紀錄助手", layout="centered")

st.title("🥗 飲食 & 血糖穩定助手（升級版）")

# ======================
# 初始化
# ======================
if "log" not in st.session_state:
    st.session_state.log = []

# ======================
# 加入紀錄
# ======================
def add_log(food_type):
    st.session_state.log.append({
        "type": food_type,
        "time": datetime.now()
    })
    st.rerun()

# ======================
# 記錄區
# ======================
st.header("📌 今天吃了什麼（按一下=1份）")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🍳 蛋白質"):
        add_log("protein")

with col2:
    if st.button("🍚 澱粉"):
        add_log("carb")

with col3:
    if st.button("🥬 蔬菜"):
        add_log("veggie")

with col4:
    if st.button("🍎 水果"):
        add_log("fruit")

with col5:
    if st.button("🧋 含糖"):
        add_log("sugar")

# ======================
# 統計
# ======================
df = pd.DataFrame(st.session_state.log)

st.header("📊 今日吃了多少（份數）")

if df.empty:
    st.info("今天還沒有紀錄")
else:
    counts = df["type"].value_counts()

    protein = counts.get("protein", 0)
    carb = counts.get("carb", 0)
    veggie = counts.get("veggie", 0)
    fruit = counts.get("fruit", 0)
    sugar = counts.get("sugar", 0)

    # 顯示數量
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🍳 蛋白質（份）", protein)
        st.metric("🍚 澱粉（份）", carb)

    with col2:
        st.metric("🥬 蔬菜（份）", veggie)
        st.metric("🍎 水果（份）", fruit)

    with col3:
        st.metric("🧋 含糖（次）", sugar)

    # ======================
    # 評分
    # ======================
    score = 100
    tips = []

    if protein < 2:
        score -= 20
        tips.append("蛋白質不足（建議至少2份：蛋/豆漿/肉）")

    if carb > protein:
        score -= 15
        tips.append("澱粉偏多（飯/麵要減量）")

    if sugar > 0:
        score -= 20
        tips.append("今天有含糖，血糖波動較大")

    if fruit > 2:
        score -= 10
        tips.append("水果超過2份（建議1~2份）")

    if veggie < 1:
        score -= 10
        tips.append("蔬菜不足")

    st.subheader(f"🔥 今日分數：{score}/100")

    if score >= 80:
        st.success("狀態穩 👍 很好")
    elif score >= 60:
        st.warning("還可以，但可以再優化")
    else:
        st.error("今天血糖波動可能較大")

    # 建議
    st.write("### 💡 建議")
    for t in tips:
        st.write("•", t)

# ======================
# 清除
# ======================
st.header("🧹 管理")

if st.button("清空今天紀錄"):
    st.session_state.log = []
    st.rerun()

# ======================
# 說明
# ======================
st.header("📖 什麼是一份？")

st.write("""
✔ 1份蛋白質 = 1顆蛋 / 1塊肉 / 1杯豆漿  
✔ 1份澱粉 = 半碗飯 / 1片麵包 / 1小份麵  
✔ 1份水果 = 1顆小水果 / 半碗切水果  
✔ 1份蔬菜 = 一碗煮熟蔬菜  
✔ 含糖 = 任何甜飲 / 甜點
""")

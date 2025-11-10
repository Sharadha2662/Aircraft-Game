import streamlit as st
import time

st.set_page_config(page_title="Aircraft Game", page_icon="✈️", layout="centered")

st.title("✈️ Aircraft Game")
st.subheader("A 2D Python Aircraft Shooting Game")

st.markdown("""
Welcome to the **Aircraft Game**, a fun and interactive 2D shooter game built using **Python** and **Pygame**!  
Control your aircraft, dodge enemy bullets, and take down enemy planes to score points.

---

""")

st.header("🎮 Gameplay Preview")
st.image("screenshot.png", caption="Aircraft Game Screenshot", use_container_width=True)

st.info("👉 Upload a gameplay screenshot named 'screenshot.png' for a better preview!")

st.header("🕹️ Play Simulation")

if "score" not in st.session_state:
    st.session_state.score = 0
if "playing" not in st.session_state:
    st.session_state.playing = False

if st.button("🚀 Start Game"):
    st.session_state.playing = True
    st.session_state.score = 0
    st.success("Game started! Use your aircraft to dodge enemies.")
    with st.spinner("Flying..."):
        for i in range(5):
            time.sleep(1)
            st.session_state.score += 10
        st.balloons()
    st.success(f"🎯 You finished with a score of {st.session_state.score}!")

st.header("📥 How to Play Locally")

st.markdown("""
1. Clone or download the game:
   ```bash
   git clone https://github.com/Sharadha2662/Aircraft-Game.git
   cd Aircraft-Game

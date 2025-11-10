import streamlit as st
import subprocess
import sys
import os

# ----------------------------------------------------
# Title and Description
# ----------------------------------------------------
st.set_page_config(page_title="Aircraft Game", page_icon="✈️", layout="centered")

st.markdown("""
    <h1 style='text-align:center; color:#00BFFF;'>✈️ Aircraft Game</h1>
    <h3 style='text-align:center; color:white;'>Developed in Python</h3>
""", unsafe_allow_html=True)

st.write("Welcome to the Aircraft Game project! 🚀")
st.write("""
This game was built using **Python** and **Pygame**, where you can control an aircraft and avoid obstacles.
You can view and run the game locally on your system, or explore the project code below.
""")

# ----------------------------------------------------
# Project Overview
# ----------------------------------------------------
st.header("🎮 How It Works")
st.markdown("""
- The game is built using the **Pygame** library.
- You can move the aircraft left or right.
- Avoid obstacles to survive longer.
- Score increases with your flight time!
""")

# ----------------------------------------------------
# Button to Run Game Locally
# ----------------------------------------------------
st.header("▶️ Run the Game (Locally)")
st.markdown("""
If you're running this project on your computer, click the button below to launch the game window.
(Note: This won't work on Streamlit Cloud because pygame needs a local display.)
""")

if st.button("Run Aircraft Game Locally"):
    try:
        python = sys.executable
        game_path = os.path.join(os.getcwd(), "main.py")
        subprocess.Popen([python, game_path])
        st.success("Game launched successfully! Check your system window to play.")
    except Exception as e:
        st.error(f"Error launching the game: {e}")

# ----------------------------------------------------
# GitHub Link
# ----------------------------------------------------
st.header("🌐 Project Repository")
st.markdown("""
You can view the full project code and resources here:  
👉 [GitHub: Sharadha2662/Aircraft-Game](https://github.com/Sharadha2662/Aircraft-Game)
""")

# ----------------------------------------------------
# Footer
# ----------------------------------------------------
st.markdown("""
---
<h4 style='text-align:center; color:gray;'>Developed with ❤️ by Sharadha</h4>
""", unsafe_allow_html=True)

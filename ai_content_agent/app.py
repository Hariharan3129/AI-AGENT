import streamlit as st
from streamlit_option_menu import option_menu
from agent import content_agent

st.set_page_config(
    page_title="AI Content Creator",
    page_icon="🎬",
    layout="wide"
)

# Sidebar Menu
with st.sidebar:
    selected = option_menu(
        menu_title="AI Creator",
        options=["Dashboard", "Content Generator", "Content Calendar", "Trending Topics"],
        icons=["house", "camera-video", "calendar", "graph-up"],
        menu_icon="robot",
        default_index=0
    )

# ---------------- DASHBOARD ----------------

if selected == "Dashboard":

    st.title("🤖 AI Content Creator Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Posts Generated", "128")
    col2.metric("Ideas Created", "54")
    col3.metric("Platforms", "3")

    st.write("Welcome to your AI content automation dashboard.")

# ---------------- CONTENT GENERATOR ----------------

if selected == "Content Generator":

    st.title("🎬 Content Generator")

    topic = st.text_input("Enter Content Topic")

    platform = st.selectbox(
        "Select Platform",
        ["Instagram", "YouTube", "TikTok"]
    )

    if st.button("Generate Content"):

        if topic == "":
            st.warning("Please enter a topic")
        else:

            result = content_agent(topic, platform)

            st.success("Content Generated!")

            st.markdown("## Generated Content")

            st.write(result)

# ---------------- CONTENT CALENDAR ----------------

if selected == "Content Calendar":

    st.title("📅 AI Content Calendar")

    niche = st.text_input("Enter your content niche")

    if st.button("Generate 30 Day Content Plan"):

        st.write("Day 1 – Introduction post")
        st.write("Day 2 – Tips related to niche")
        st.write("Day 3 – Educational content")
        st.write("Day 4 – Behind the scenes")
        st.write("Day 5 – Engagement question")

# ---------------- TRENDING TOPICS ----------------

if selected == "Trending Topics":

    st.title("📈 Trending Content Ideas")

    st.write("🔥 AI Suggested Topics")

    topics = [
        "Morning routine vlog",
        "Top travel destinations",
        "AI tools for productivity",
        "Hidden nature spots",
        "Daily motivation reels"
    ]

    for t in topics:
        st.write("•", t)
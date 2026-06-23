import streamlit as st
import random

# Page Config
st.set_page_config(
    page_title="Welcome to the magical world of wizards🦉🔮",
    page_icon="🪄",
    layout="wide"
)

# Music
audio_file = open("mp4.mp4", "rb")
audio_bytes = audio_file.read()
st.audio(audio_bytes, format="audio/mp4")

# Magical Theme + Animations
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(180deg, #0d0b1f 0%, #1c103d 100%);
    color: white;
}

/* Stars */
.stApp::before {
    content: "";
    position: fixed;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    background-image:
        radial-gradient(white 1px, transparent 1px);
    background-size: 40px 40px;
    opacity: 0.25;
    pointer-events: none;
}

/* Glowing Title */
.main-title {
    text-align:center;
    font-size:60px;
    color:#ffd700;
    animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
    from {
        text-shadow: 0 0 10px gold;
    }
    to {
        text-shadow:
        0 0 20px gold,
        0 0 40px gold,
        0 0 60px gold;
    }
}

/* Floating Candles */
.candle {
    position: fixed;
    font-size: 40px;
    animation: float 4s ease-in-out infinite;
}

.c1 {
    top: 120px;
    left: 100px;
}

.c2 {
    top: 180px;
    right: 120px;
}

.c3 {
    top: 300px;
    left: 300px;
}

@keyframes float {
    0% {transform: translateY(0px);}
    50% {transform: translateY(-20px);}
    100% {transform: translateY(0px);}
}

</style>

<div class="candle c1">🕯️</div>
<div class="candle c2">🕯️</div>
<div class="candle c3">🕯️</div>

""", unsafe_allow_html=True)

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "house" not in st.session_state:
    st.session_state.house = None

if "points" not in st.session_state:
    st.session_state.points = random.randint(50, 300)

# Login Page
if not st.session_state.logged_in:

    st.markdown(
        "<h1 class='main-title'>🪄 Wizard Portal</h1>",
        unsafe_allow_html=True
    )

    st.subheader("Welcome to the world of magic! 🌟")

    username = st.text_input("Wizard Name")
    password = st.text_input("Secret Spell", type="password")

    if st.button("Begin Magical Journey"):
        if username and password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Remember, every wizard needs a name and a secret spell!")

# Main Portal
else:

    st.sidebar.title("🏰 Navigation")

    page = st.sidebar.radio(
        "Choose",
        [
            "Dashboard",
            "Sorting Hat",
            "Spellbook",
            "House Points"
        ]
    )

    if page == "Dashboard":

        st.markdown(
            f"<h1 class='main-title'>Welcome {st.session_state.username} ✨</h1>",
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🪄 Wizard Level", "1")

        with col2:
            st.metric(
                "🏆 House Points",
                st.session_state.points
            )

        with col3:
            st.metric(
                "📜 Spells Learned",
                "12"
            )

        if st.session_state.house:
            st.success(
                f"🏰 Your House: {st.session_state.house}"
            )

    elif page == "Sorting Hat":

        st.title("🎩Time to select your House")

        st.write(
            "Place the magical Sorting Hat on your head..."
        )

        if st.button("Place the Sorting Hat"):

            house = random.choice([
                "Ravenclaw 🔮",
                "Hufflepuff 🦁",
                "Slytherin 🐍",
                "Gryffindor ⚡"
            ])

            st.session_state.house = house

            
            st.success(
                f"You belong to {house}"
            )

    elif page == "Spellbook":

        st.title("📚Secret Spells")

        spells = [
            "✨ Reparo",
            "🔥 Avada Kedavra",
            "💧 Aquarius",
            "🌪️ Expecto Patronum",
            "🌑 Sectumsempra",
            "⚡ Expelliarmus",
            "🕯️ Alohomora",
        ]

        for spell in spells:
            st.info(spell)

    elif page == "House Points":

        st.title("Wizards Ranking🔮")

        leaderboard = {
            "Ravenclaw 🔮": 750,
            "Hufflepuff 🦁": 790,
            "Slytherin 🐍": 720,
            "Gryffindor ⚡": 800
        }

        st.bar_chart(leaderboard)
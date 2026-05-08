import streamlit as st
import random
import time
from datetime import datetime

# =========================================================
# Page Setup
# =========================================================
st.set_page_config(
    page_title="Mobile Reaction Game",
    page_icon="🎮",
    layout="centered"
)

TOTAL_ROUNDS = 20


# =========================================================
# Session State Setup
# =========================================================
def initialize_game_state():
    if "score" not in st.session_state:
        st.session_state.score = 0

    if "round_no" not in st.session_state:
        st.session_state.round_no = 1

    if "target_number" not in st.session_state:
        st.session_state.target_number = random.randint(1, 4)

    if "message" not in st.session_state:
        st.session_state.message = "Press Start Game to begin."

    if "game_started" not in st.session_state:
        st.session_state.game_started = False

    if "game_over" not in st.session_state:
        st.session_state.game_over = False

    if "start_time" not in st.session_state:
        st.session_state.start_time = None

    if "best_time" not in st.session_state:
        st.session_state.best_time = None

    if "reaction_times" not in st.session_state:
        st.session_state.reaction_times = []

    if "correct_count" not in st.session_state:
        st.session_state.correct_count = 0

    if "wrong_count" not in st.session_state:
        st.session_state.wrong_count = 0


initialize_game_state()


# =========================================================
# Game Functions
# =========================================================
def start_new_round():
    st.session_state.target_number = random.randint(1, 4)
    st.session_state.start_time = time.time()
    st.session_state.message = "Tap the correct number as fast as possible."


def start_game():
    st.session_state.score = 0
    st.session_state.round_no = 1
    st.session_state.correct_count = 0
    st.session_state.wrong_count = 0
    st.session_state.reaction_times = []
    st.session_state.best_time = None
    st.session_state.game_started = True
    st.session_state.game_over = False
    start_new_round()


def finish_game():
    st.session_state.game_started = False
    st.session_state.game_over = True
    st.session_state.start_time = None
    st.session_state.message = "Game completed. Review your final result."


def check_answer(number_clicked):
    if st.session_state.start_time is None:
        st.session_state.message = "Press Start Game first."
        return

    reaction_time = time.time() - st.session_state.start_time

    if number_clicked == st.session_state.target_number:
        st.session_state.score += 1
        st.session_state.correct_count += 1
        st.session_state.reaction_times.append(reaction_time)

        if st.session_state.best_time is None or reaction_time < st.session_state.best_time:
            st.session_state.best_time = reaction_time

        st.session_state.message = "Correct! Reaction time: {:.2f} seconds".format(reaction_time)
    else:
        st.session_state.score -= 1
        st.session_state.wrong_count += 1
        st.session_state.message = "Wrong button. One point deducted."

    if st.session_state.round_no >= TOTAL_ROUNDS:
        finish_game()
    else:
        st.session_state.round_no += 1
        start_new_round()


def reset_game():
    st.session_state.score = 0
    st.session_state.round_no = 1
    st.session_state.target_number = random.randint(1, 4)
    st.session_state.message = "Game reset. Press Start Game to begin."
    st.session_state.game_started = False
    st.session_state.game_over = False
    st.session_state.start_time = None
    st.session_state.best_time = None
    st.session_state.reaction_times = []
    st.session_state.correct_count = 0
    st.session_state.wrong_count = 0


def get_average_reaction_time():
    if len(st.session_state.reaction_times) == 0:
        return None

    return sum(st.session_state.reaction_times) / len(st.session_state.reaction_times)


def get_accuracy():
    total_attempts = st.session_state.correct_count + st.session_state.wrong_count

    if total_attempts == 0:
        return 0

    return (st.session_state.correct_count / total_attempts) * 100


def get_rating():
    accuracy = get_accuracy()
    avg_time = get_average_reaction_time()

    if avg_time is None:
        return "No Rating"

    if accuracy >= 90 and avg_time <= 0.80:
        return "Outstanding"
    elif accuracy >= 80 and avg_time <= 1.20:
        return "Excellent"
    elif accuracy >= 70 and avg_time <= 1.80:
        return "Good"
    elif accuracy >= 50:
        return "Needs Practice"
    else:
        return "Try Again"


# =========================================================
# Styling
# =========================================================
st.markdown(
    """
    <style>
    .main-title {
        text-align: center;
        font-size: 34px;
        font-weight: 900;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        font-size: 16px;
        color: #777777;
        margin-bottom: 22px;
    }

    .score-card {
        background: #f5f5f5;
        color: #111111;
        padding: 16px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 12px;
        border: 1px solid #dddddd;
        font-size: 18px;
        min-height: 70px;
    }

    .score-card b {
        font-size: 15px;
        color: #555555;
    }

    .target-box {
        background: #111111;
        color: white;
        padding: 28px;
        border-radius: 22px;
        text-align: center;
        font-size: 44px;
        font-weight: 900;
        margin-top: 15px;
        margin-bottom: 20px;
    }

    .message-box {
        background: #eef5ff;
        color: #222222;
        padding: 15px;
        border-radius: 15px;
        border: 1px solid #c9ddff;
        text-align: center;
        font-size: 18px;
        margin-bottom: 15px;
    }

    .result-box {
        background: #ffffff;
        color: #111111;
        padding: 24px;
        border-radius: 22px;
        border: 1px solid #dddddd;
        margin-top: 15px;
        margin-bottom: 20px;
        text-align: center;
    }

    .result-title {
        font-size: 30px;
        font-weight: 900;
        margin-bottom: 10px;
    }

    .result-rating {
        font-size: 28px;
        font-weight: 900;
        margin-top: 15px;
        padding: 12px;
        border-radius: 16px;
        background: #111111;
        color: #ffffff;
    }

    .result-line {
        font-size: 18px;
        margin: 8px 0;
    }

    div.stButton > button {
        height: 62px;
        font-size: 22px;
        font-weight: 800;
        border-radius: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# Page Header
# =========================================================
st.markdown("<div class='main-title'>🎮 Reaction Speed Game</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-title'>20-round mobile reaction challenge</div>",
    unsafe_allow_html=True
)


# =========================================================
# Top Score Cards
# =========================================================
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        "<div class='score-card'><b>Score</b><br>{}</div>".format(st.session_state.score),
        unsafe_allow_html=True
    )

with col2:
    display_round = st.session_state.round_no

    if st.session_state.game_over:
        display_round = TOTAL_ROUNDS

    st.markdown(
        "<div class='score-card'><b>Round</b><br>{}/{}</div>".format(display_round, TOTAL_ROUNDS),
        unsafe_allow_html=True
    )

with col3:
    best_time_text = "-"

    if st.session_state.best_time is not None:
        best_time_text = "{:.2f}s".format(st.session_state.best_time)

    st.markdown(
        "<div class='score-card'><b>Best</b><br>{}</div>".format(best_time_text),
        unsafe_allow_html=True
    )


# =========================================================
# Message Area
# =========================================================
st.markdown(
    "<div class='message-box'>{}</div>".format(st.session_state.message),
    unsafe_allow_html=True
)


# =========================================================
# Game Over Screen
# =========================================================
if st.session_state.game_over:
    avg_time = get_average_reaction_time()
    accuracy = get_accuracy()
    rating = get_rating()

    avg_time_text = "-"
    if avg_time is not None:
        avg_time_text = "{:.2f} seconds".format(avg_time)

    best_time_text = "-"
    if st.session_state.best_time is not None:
        best_time_text = "{:.2f} seconds".format(st.session_state.best_time)

    st.markdown(
        """
        <div class='result-box'>
            <div class='result-title'>🏁 Game Completed</div>
            <div class='result-line'><b>Final Score:</b> {score}</div>
            <div class='result-line'><b>Correct:</b> {correct}</div>
            <div class='result-line'><b>Wrong:</b> {wrong}</div>
            <div class='result-line'><b>Accuracy:</b> {accuracy:.1f}%</div>
            <div class='result-line'><b>Best Reaction Time:</b> {best_time}</div>
            <div class='result-line'><b>Average Reaction Time:</b> {avg_time}</div>
            <div class='result-rating'>{rating}</div>
        </div>
        """.format(
            score=st.session_state.score,
            correct=st.session_state.correct_count,
            wrong=st.session_state.wrong_count,
            accuracy=accuracy,
            best_time=best_time_text,
            avg_time=avg_time_text,
            rating=rating
        ),
        unsafe_allow_html=True
    )

    if st.button("Play Again", use_container_width=True):
        start_game()
        st.rerun()

    if st.button("Reset Game", use_container_width=True):
        reset_game()
        st.rerun()


# =========================================================
# Start Screen
# =========================================================
elif not st.session_state.game_started:
    st.markdown(
        """
        <div class='result-box'>
            <div class='result-title'>Ready?</div>
            <div class='result-line'>You will play 20 rounds.</div>
            <div class='result-line'>Tap the matching number as fast as possible.</div>
            <div class='result-line'>Correct = +1 point</div>
            <div class='result-line'>Wrong = -1 point</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Start Game", use_container_width=True):
        start_game()
        st.rerun()


# =========================================================
# Active Game Screen
# =========================================================
else:
    st.markdown(
        "<div class='target-box'>Tap: {}</div>".format(st.session_state.target_number),
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)
    c3, c4 = st.columns(2)

    with c1:
        if st.button("1", use_container_width=True):
            check_answer(1)
            st.rerun()

    with c2:
        if st.button("2", use_container_width=True):
            check_answer(2)
            st.rerun()

    with c3:
        if st.button("3", use_container_width=True):
            check_answer(3)
            st.rerun()

    with c4:
        if st.button("4", use_container_width=True):
            check_answer(4)
            st.rerun()

    st.divider()

    if st.button("Reset Game", use_container_width=True):
        reset_game()
        st.rerun()


# =========================================================
# Footer
# =========================================================
st.caption("Last loaded: {}".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
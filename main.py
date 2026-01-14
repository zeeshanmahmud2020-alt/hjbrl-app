import streamlit as st
import random
import requests
import unicodedata

# 1. Setup & Styling
st.set_page_config(page_title="H J B R L", layout="centered")

# Custom CSS to make buttons look like Scrabble tiles
st.markdown("""
    <style>
    div.stButton > button {
        background-color: #FFC107;
        color: black;
        font-weight: bold;
        font-size: 24px;
        height: 60px;
        width: 60px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Dictionary Loading (MinhasKamal)
DICT_URL = "https://raw.githubusercontent.com/MinhasKamal/BengaliDictionary/master/BengaliWordList_40.txt"

@st.cache_data
def load_dict():
    try:
        res = requests.get(DICT_URL)
        return {unicodedata.normalize('NFC', w.strip()) for w in res.text.splitlines()}
    except:
        return {"বল", "বরণ", "কর"}

valid_words = load_dict()

# 3. Game State
if 'hand' not in st.session_state:
    consonants = ["ক", "খ", "গ", "ঘ", "চ", "জ", "ত", "দ", "ন", "প", "ব", "ম", "ল", "স"]
    vowels = ["া", "ি", "ু", "ে", "ো", ""]
    st.session_state.hand = [random.choice(consonants) + random.choice(vowels) for _ in range(7)]
    st.session_state.current_word = ""
    st.session_state.score = 0

# 4. UI Layout
st.title("H J B R L")
st.write(f"### Score: {st.session_state.score}")

# Word Display Box
st.info(f"Current Word: **{st.session_state.current_word}**")

# Tile Rack
cols = st.columns(7)
for i, tile in enumerate(st.session_state.hand):
    if cols[i].button(tile, key=f"t_{i}"):
        st.session_state.current_word += tile
        st.rerun()

st.divider()

# Action Buttons
c1, c2, c3 = st.columns(3)

if c1.button("CLEAR"):
    st.session_state.current_word = ""
    st.rerun()

if c2.button("SUBMIT"):
    word = unicodedata.normalize('NFC', st.session_state.current_word)
    if word in valid_words:
        st.session_state.score += len(word) * 10
        st.success(f"✅ সঠিক! {word}")
        # Refresh hand
        st.session_state.hand = [random.choice(["ক", "খ", "গ", "ঘ", "চ", "জ", "ত", "দ", "ন", "প", "ব", "ম", "ল", "স"]) + random.choice(["া", "ি", "ু", "ে", "ো", ""]) for _ in range(7)]
        st.session_state.current_word = ""
        st.rerun()
    else:
        st.error("❌ অভিধানে নেই")

if c3.button("RESHUFFLE"):
    st.session_state.hand = [random.choice(["ক", "খ", "গ", "ঘ", "চ", "জ", "ত", "দ", "ন", "প", "ব", "ম", "ল", "স"]) + random.choice(["া", "ি", "ু", "ে", "ো", ""]) for _ in range(7)]
    st.session_state.current_word = ""
    st.rerun()

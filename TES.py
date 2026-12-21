import os
import streamlit as st

try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
except:
    BASE_DIR = os.getcwd()

DATA_DIR = os.path.join(BASE_DIR, "tugas")
FILE_TUGAS = os.path.join(DATA_DIR, "tugas.json")


prioritas = ["sedang", "tinggi", "monyet"]


st.set_page_config(
    page_title = "AYYUUUUU.",
    page_icon = "😍",
    layout ="wide",
    initial_sidebar_state="expanded"
)


option = st.selectbox(
    "kamu ayu?",
    ("enggak", "iya"),
)

if st.button("KLIK SAYANG❤️"):
    if option == "iya":
        st.balloons()
        st.title("AKU KANGEN KAMU")
        st.caption("kamun imut banget ciii")



import streamlit as st

DEFAULT = {
    "link": None,
    "notes": None,
    "cards": None,
    "card_pos": 0,
    "flipped": False,
    "quiz": None,
    "quiz_problems": [],
    "quiz_submitted": False,
    "log": []
}
# import streamlit as st
# # Normal variable: reset to 0 on every click
# count = 0
# if st.button("Normal click"):
# count = count + 1
# st.write("Normal count:", count)
# # Session state: remembered across clicks
# if "clicks" not in st.session_state:
# st.session_state.clicks = 0
# if st.button("Session click"):
# st.session_state.clicks = st.session_state.clicks + 1
# st.write("Session count:", st.session_state.clicks)

# -------------------------------------- Setting Page Configuration --------------------------
st.set_page_config(page_title = "LectureLab", page_icon = "🎓", layout = "wide")

# -------------------------------------- init_state() ----------------------------------------
def init_state():
    for key, value in DEFAULT.items():
        if key not in st.session_state:
            st.session_state[key] = value.copy() if isinstance(value, list) else value

# -------------------------------------- reset_state() ------------------------------------------
def reset_state():
    for key, value in DEFAULT.items():
        st.session_state[key] = value.copy() if isinstance(value, list) else value
    st.rerun()

# -------------------------------------- show_input_screen() ------------------------------------
def show_input_screen(client, level, language):
    pass

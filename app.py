import streamlit as st
import gemini_client, helpers, config

# -------------------------------------- Constants --------------------------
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
    # Using markdown to make INPUT SCREEN look good and live
    st.markdown(
    f"""
    <style>
    @keyframes floatCap {{
        0%, 100% {{ transform: translateY(0px) rotate(-4deg); }}
        50% {{ transform: translateY(-6px) rotate(4deg); }}
    }}
    @keyframes flowGradient {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}
    @keyframes fadeSlideUp {{
        0% {{ opacity: 0; transform: translateY(10px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.4; transform: scale(1.3); }}
    }}

    .ll-title-row {{
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 0.35rem;
    }}
    .ll-cap {{
        font-size: 3.1rem;
        display: inline-block;
        animation: floatCap 3s ease-in-out infinite;
    }}
    .ll-title {{
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #F8FAFC, #818CF8, #38BDF8, #C084FC, #F8FAFC);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: flowGradient 5s ease infinite;
        letter-spacing: -0.5px;
    }}
    .ll-subheader {{
        font-size: 1.45rem;
        font-weight: 600;
        color: #F1F5F9;
        margin-bottom: 0.65rem;
        animation: fadeSlideUp 0.6s ease-out both;
    }}
    .ll-caption {{
        display: flex;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
        font-size: 0.92rem;
        color: #94A3B8;
        margin-bottom: 1.25rem;
        animation: fadeSlideUp 0.9s ease-out both;
    }}
    .ll-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #6366F1;
        box-shadow: 0 0 8px #6366F1;
        display: inline-block;
        animation: pulseDot 1.8s infinite;
    }}
    .ll-badge {{
        background: rgba(99, 102, 241, 0.16);
        border: 1px solid rgba(99, 102, 241, 0.45);
        color: #C7D2FE;
        padding: 2px 9px;
        border-radius: 999px;
        font-weight: 600;
    }}
    /* Glassmorphic Form Card */
    [data-testid="stForm"] {{
        background: rgba(30, 41, 59, 0.55);
        border: 1px solid rgba(99, 102, 241, 0.28);
        border-radius: 16px;
        padding: 1.5rem 1.75rem;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        backdrop-filter: blur(10px);
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }}
    [data-testid="stForm"]:focus-within {{
        border-color: #818CF8;
        box-shadow: 0 0 28px rgba(99, 102, 241, 0.28);
    }}

    /* Sleek Text Input Box */
    [data-testid="stTextInput"] input {{
        background-color: #0F172A !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        padding: 0.75rem 1rem !important;
        font-size: 1rem !important;
        color: #F8FAFC !important;
        transition: all 0.25s ease !important;
    }}
    [data-testid="stTextInput"] input:focus {{
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.25) !important;
    }}

    /* Gradient Submit Button */
    [data-testid="stFormSubmitButton"] button {{
        background: linear-gradient(90deg, #6366F1, #4F46E5, #38BDF8) !important;
        background-size: 200% auto !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 1.5rem !important;
        margin-top: 0.4rem !important;
        transition: all 0.3s ease !important;
    }}
    [data-testid="stFormSubmitButton"] button:hover {{
        background-position: right center !important;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(99, 102, 241, 0.45) !important;
    }}
    </style>

    <div class="ll-title-row">
        <span class="ll-cap">🎓</span>
        <span class="ll-title">LectureLab</span>
    </div>
    <div class="ll-subheader">
        Turn any YouTube lecture into an interactive study kit.
    </div>
    <div class="ll-caption">
        <span class="ll-dot"></span>
        <span>Mode: <span class="ll-badge">{level}</span> · Language: <span class="ll-badge">{language}</span> — Get structured notes, flashcards, and an auto-graded quiz in seconds.</span>
    </div>
    """,
    unsafe_allow_html=True,
    )

    with st.form("lecture_form"):
        url = st.text_input(
            "Paste YouTube lecture link",
            placeholder="https://www.youtube.com/watch?v=..."
        )
        submitted = st.form_submit_button("Build Study Kit", type="primary")

    if submitted:
        if client is None:
            st.error("API key missing. Add GEMINI_API_KEY to your .env file.")
            st.stop()

        vid_id = helpers.youtube_id(url)
        if vid_id is None:
            st.error("That doesn't look like a YouTube video link.")
            st.stop()

        st.session_state.link = "https://www.youtube.com/watch?v=" + vid_id
        with st.spinner("Watching the lecture..."):
            st.session_state.notes = gemini_client.extract_notes(
                client,
                st.session_state.link,
                level,
                language,
                st.session_state.log
             )
        st.rerun()

# -------------------------------------- show_input_screen() ------------------------------------
def show_flashcard_tab(client, count, language):
    if st.session_state.cards is None:
        with st.button("Generate Flashcards"):
            st.session_state.cards = gemini_client.make_flashcards(
                client,
                st.session_state.notes,
                count,
                language,
                st.session_state.log
            )
        st.rerun()
        
# ===================================================== Main =================================================
st.set_page_config(page_title = "LectureLab", page_icon = "🎓", layout = "wide")  # Setting Page Configuration

init_state()
client = gemini_client.get_client()

with st.sidebar:
    language = st.selectbox("Language",config.LANGUAGES)
    level = st.selectbox("Level",config.LEVELS)
    flashcard_count = st.slider("Flashcards", 5, 20, 10)
    quiz_count = st.slider("Quiz questions", 3, 15, 5)
    if st.button("New video", width= "stretch"):
        reset_state()

if st.session_state.notes is None: 
    show_input_screen(client, level, language)
else:
    notes = st.session_state.notes
    col1, col2 = st.columns(2)

    with col1:
        st.video(st.session_state.link)

    with col2:
        st.markdown(
        f"""
        <style>
        @keyframes titleShimmer {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}
        @keyframes titleSlideIn {{
            0% {{ opacity: 0; transform: translateY(10px); }}
            100% {{ opacity: 1; transform: translateY(0); }}
        }}
        .lecture-title {{
            font-size: 2.25rem;
            font-weight: 800;
            line-height: 1.25;
            margin-bottom: 0.65rem;
            background: linear-gradient(90deg, #F8FAFC, #818CF8, #38BDF8, #C084FC, #F8FAFC);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: titleShimmer 5s ease infinite, titleSlideIn 0.6s ease-out both;
        }}
        .lecture-divider {{
            height: 2px;
            width: 100%;
            border-radius: 999px;
            background: linear-gradient(90deg, #6366F1, #38BDF8, transparent);
            margin: 0.5rem 0 1rem 0;
            animation: titleSlideIn 0.8s ease-out both;
        }}
        </style>
        <div class="lecture-title">{notes["title"]}</div>
        <div class="lecture-divider"></div>
        """,
        unsafe_allow_html=True,
        text_alignment= "center"
        )
        st.markdown("**<span style='font-size:1.25rem;'>***Summary***</span>**", unsafe_allow_html=True)
        with st.container(border=True):
            st.write(notes["summary"])

    st.divider()

    tab1, tab2, tab3 = st.tabs(["Flashcards", "Quiz", "Usage"])
    with tab1:
        pass
    with tab2:
        pass
    with tab3:
        pass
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
    /* Constrain and center main content container for the landing hero */
    .block-container {{
        max-width: 780px !important;
        padding-top: 4.5rem !important;
        padding-bottom: 3rem !important;
    }}

    /* Subtle radial ambient glow behind the hero */
    [data-testid="stAppViewContainer"] {{
        background: radial-gradient(circle at 50% 18%, rgba(99, 102, 241, 0.14), transparent 55%), #0B1120;
    }}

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
        0% {{ opacity: 0; transform: translateY(12px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.4; transform: scale(1.35); }}
    }}

    .ll-hero {{
        text-align: center;
        margin-bottom: 1.75rem;
    }}
    .ll-title-row {{
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 14px;
        margin-bottom: 0.5rem;
    }}
    .ll-cap {{
        font-size: 3.3rem;
        display: inline-block;
        animation: floatCap 3s ease-in-out infinite;
    }}
    .ll-title {{
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #F8FAFC, #818CF8, #38BDF8, #C084FC, #F8FAFC);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: flowGradient 5s ease infinite;
        letter-spacing: -0.8px;
    }}
    .ll-subheader {{
        font-size: 1.35rem;
        font-weight: 500;
        color: #E2E8F0;
        margin-bottom: 0.9rem;
        animation: fadeSlideUp 0.6s ease-out both;
    }}
    .ll-pill-bar {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-wrap: wrap;
        gap: 10px;
        background: rgba(30, 41, 59, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.18);
        padding: 6px 16px;
        border-radius: 999px;
        font-size: 0.88rem;
        color: #94A3B8;
        animation: fadeSlideUp 0.8s ease-out both;
    }}
    .ll-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #38BDF8;
        box-shadow: 0 0 8px #38BDF8;
        display: inline-block;
        animation: pulseDot 1.8s infinite;
    }}
    .ll-badge {{
        background: rgba(99, 102, 241, 0.2);
        border: 1px solid rgba(129, 140, 248, 0.45);
        color: #C7D2FE;
        padding: 1px 10px;
        border-radius: 999px;
        font-weight: 600;
    }}

    /* Glassmorphic Form Card */
    [data-testid="stForm"] {{
        background: rgba(15, 23, 42, 0.72) !important;
        border: 1px solid rgba(99, 102, 241, 0.32) !important;
        border-radius: 18px !important;
        padding: 1.75rem 2rem !important;
        box-shadow: 0 20px 45px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.06) !important;
        backdrop-filter: blur(12px);
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
        animation: fadeSlideUp 0.9s ease-out both;
    }}
    [data-testid="stForm"]:focus-within {{
        border-color: #818CF8 !important;
        box-shadow: 0 0 32px rgba(99, 102, 241, 0.32) !important;
    }}

    /* Input Label & Box */
    [data-testid="stTextInput"] label p {{
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        color: #CBD5E1 !important;
        margin-bottom: 0.25rem !important;
    }}
    [data-testid="stTextInput"] input {{
        background-color: #090D16 !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        padding: 0.85rem 1.1rem !important;
        font-size: 1rem !important;
        color: #F8FAFC !important;
        transition: all 0.25s ease !important;
    }}
    [data-testid="stTextInput"] input:focus {{
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.25) !important;
    }}

    /* Full-Width Gradient CTA Button */
    [data-testid="stFormSubmitButton"] {{
        width: 100% !important;
    }}
    [data-testid="stFormSubmitButton"] button {{
        width: 100% !important;
        background: linear-gradient(90deg, #6366F1, #4F46E5, #38BDF8) !important;
        background-size: 200% auto !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        letter-spacing: 0.2px !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        margin-top: 0.5rem !important;
        transition: all 0.3s ease !important;
    }}
    [data-testid="stFormSubmitButton"] button:hover {{
        background-position: right center !important;
        transform: translateY(-2px);
        box-shadow: 0 10px 24px rgba(99, 102, 241, 0.45) !important;
    }}

    /* Feature Chips Below Form */
    .ll-features {{
        display: flex;
        justify-content: center;
        gap: 1.5rem;
        flex-wrap: wrap;
        margin-top: 1.5rem;
        color: #94A3B8;
        font-size: 0.88rem;
        animation: fadeSlideUp 1.1s ease-out both;
    }}
    .ll-feature-item {{
        display: flex;
        align-items: center;
        gap: 6px;
    }}
    </style>

    <div class="ll-hero">
        <div class="ll-title-row">
            <span class="ll-cap">🎓</span>
            <span class="ll-title">LectureLab</span>
        </div>
        <div class="ll-subheader">
            Turn any YouTube lecture into an interactive study kit.
        </div>
        <div class="ll-pill-bar">
            <span class="ll-dot"></span>
            <span>Mode: <span class="ll-badge">{level}</span></span>
            <span>·</span>
            <span>Language: <span class="ll-badge">{language}</span></span>
        </div>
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

# -------------------------------------- show_flashcard_tab() ------------------------------------
def show_flashcard_tab(client, count, language):
    if not st.session_state.cards:
        if st.button("Generate Flashcards", width="stretch"):
            with st.spinner("Generating flashcards..."):
                st.session_state.cards = gemini_client.make_flashcards(
                    client, 
                    st.session_state.notes, 
                    count,
                    language,
                    st.session_state.log)
            st.rerun()
    else:
        cards = st.session_state.cards
        idx = st.session_state.card_pos % len(cards)
        box = cards[idx]

        _, center_col, _ = st.columns([1, 2, 1])
        with center_col:
            with st.container(border=True):
                st.header(f"Card {idx + 1} of {len(cards)}", text_alignment="center")
                if st.session_state.flipped:
                    st.markdown("***ANSWER***")
                    st.text(box["back"])
                else:
                    st.markdown("***Question***")
                    st.text(box["front"])
                    
            c1, c2, c3 = st.columns(3)

            with c1:
                if st.button("⬅️Previous", width="stretch"):
                    st.session_state.card_pos -= 1
                    st.session_state.flipped = False
                    st.rerun()
            with c2:
                label = "Show Question" if st.session_state.flipped else "Flip Card"
                if st.button(f"🔄{label}", width="stretch"):
                    st.session_state.flipped = not st.session_state.flipped
                    st.rerun()
            with c3: 
                if st.button("Next➡️",width="stretch"):
                    st.session_state.card_pos += 1
                    st.session_state.flipped = False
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
          show_flashcard_tab(client, flashcard_count, language)
    with tab2:
        pass
    with tab3:
        pass


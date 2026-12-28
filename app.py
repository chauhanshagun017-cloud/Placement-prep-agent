import tempfile
import streamlit as st
import core

st.set_page_config(page_title="PlacementPrep Agent", page_icon="💼", layout="centered")

st.markdown("""
<style>
.stApp {background:#0f172a; color:#e2e8f0;}
header[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:820px; padding-top:3rem;}
.hero {border-left:4px solid #3b82f6; padding:.2rem 0 .2rem 1.1rem; margin-bottom:1.6rem;}
.hero h1 {color:#f8fafc; font-size:2rem; margin:0; padding:0;}
.hero p {color:#94a3b8; margin:.3rem 0 0;}
.stApp h3, .stApp label p {color:#f1f5f9 !important;}
[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li {color:#e2e8f0;}
button[data-baseweb="tab"] p, button[data-testid="stTab"] p {font-weight:600; font-size:1rem;}
[data-testid="stFileUploaderDropzone"], .stTextArea textarea, .stTextInput input {
   background:#1e293b !important; color:#f8fafc !important; border-radius:8px !important;}
[data-testid="stFileUploaderDropzone"] * {color:#e2e8f0;}
[data-testid="stFileUploaderDropzone"] button {background:#334155;}
[data-testid="stFileChip"] {background:#334155 !important;}
.stButton button {background:#2563eb; border:0; border-radius:8px; padding:.6rem 1.6rem;}
.stButton button:hover {background:#1d4ed8;}
.stButton button p {color:#fff !important; font-weight:600;}
</style>
<div class="hero"><h1>PlacementPrep</h1>
<p>Resume skill-gap analysis and mock interview practice</p></div>
""", unsafe_allow_html=True)


@st.cache_resource
def get_db():
    return core.build_db()


gap_tab, mock_tab = st.tabs(["Skill gap analysis", "Mock interview"])

with gap_tab:
    pdf = st.file_uploader("Your resume (PDF)", type="pdf")
    job = st.text_area("Paste the job description", height=150)
    if st.button("Find my skill gaps"):
        if not pdf or not job:
            st.warning("Add both a resume and a job description.")
        else:
            with st.spinner("Reading and comparing..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
                    f.write(pdf.getvalue())
                st.session_state.report = core.skill_gap(core.read_resume(f.name), job)

    if "report" in st.session_state:
        with st.container(border=True):
            st.subheader("Your report")
            st.markdown(st.session_state.report)

with mock_tab:
    question = st.text_input("Question (copy one from your report)")
    answer = st.text_area("Your answer", height=130)
    if st.button("Get feedback"):
        if not question or not answer:
            st.warning("Write both a question and your answer.")
        else:
            with st.spinner("Checking..."):
                text, contexts = core.feedback(get_db(), question, answer)
            st.markdown(text)
            with st.expander("Notes used"):
                for c in contexts:
                    st.write(c)

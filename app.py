import streamlit as st
from backend import run_agent


# ---------------- Page Config ----------------

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# ---------------- Custom CSS ----------------

st.markdown(
    """
    <style>

    .main {
        background-color: #0e1117;
    }


    .title {
        text-align:center;
        font-size:45px;
        font-weight:700;
        color:#ffffff;
        margin-bottom:0px;
    }


    .subtitle {
        text-align:center;
        color:#9ca3af;
        font-size:18px;
        margin-bottom:30px;
    }


    .response-box {

        background:#161b22;
        padding:20px;
        border-radius:15px;
        border:1px solid #30363d;

        color:white;

        font-size:16px;

    }


    .card {

        background:#161b22;

        padding:15px;

        border-radius:12px;

        border:1px solid #30363d;

        margin-bottom:10px;

    }


    </style>
    """,
    unsafe_allow_html=True
)



# ---------------- Sidebar ----------------

with st.sidebar:

    st.title("🤖 AI Assistant")


    st.markdown(
        """
        ### About

        This AI assistant can:

        🌦️ Get weather information

        📈 Fetch stock prices

        💻 Execute commands

        🧠 Reason using local LLM (Ollama)

        """)


    st.divider()


    st.subheader("Example Questions")

    st.code(
        """
What is the weather in Hyderabad?

What is Apple's stock price?

Run a system command
        """
    )


# ---------------- Main UI ----------------


st.markdown(
    '<p class="title">🤖 AI Assistant</p>',
    unsafe_allow_html=True
)


st.markdown(
    '<p class="subtitle">Powered by Ollama + Python Agent Architecture</p>',
    unsafe_allow_html=True
)



# ---------------- Chat History ----------------


if "history" not in st.session_state:

    st.session_state.history = []



for chat in st.session_state.history:


    st.markdown(
        f"""
        <div class="card">

        <b>You:</b><br>
        {chat["question"]}

        <br><br>

        <b>Assistant:</b><br>
        {chat["answer"]}

        </div>
        """,

        unsafe_allow_html=True
    )



# ---------------- Input ----------------


user_query = st.chat_input(
    "Ask something..."
)



if user_query:


    with st.spinner("🤔 Thinking..."):


        response = run_agent(user_query)


    st.session_state.history.append(
        {
            "question":user_query,
            "answer":response
        }
    )


    st.rerun()
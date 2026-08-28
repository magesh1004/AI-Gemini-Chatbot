import streamlit as st
from dotenv import load_dotenv
from google import genai

# ---------------------------------------------------------
# Setup
# ---------------------------------------------------------
load_dotenv()

st.set_page_config(page_title="Gemini Chatbot", page_icon="💬", layout="centered")
st.title("💬 Gemini Chatbot")
st.caption("A simple chatbot powered by Google Gemini, built with Streamlit.")

# ---------------------------------------------------------
# Sidebar - settings
# ---------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    model_name = st.selectbox(
        "Model",
        ["gemini-3.6-flash", "gemini-2.5-flash", "gemini-2.5-pro"],
        index=0,
    )

    api_key_input = st.text_input(
        "Gemini API Key (optional if set via .env / GEMINI_API_KEY)",
        type="password",
        help="If left blank, the app will try to use the GEMINI_API_KEY environment variable (e.g. from a .env file).",
    )

    if st.button("🗑️ Clear conversation"):
        st.session_state.conversation = []
        st.rerun()

# ---------------------------------------------------------
# Client initialization
# ---------------------------------------------------------
@st.cache_resource(show_spinner=False)
def get_client(api_key: str | None):
    if api_key:
        return genai.Client(api_key=api_key)
    return genai.Client()  # falls back to GEMINI_API_KEY env var

try:
    client = get_client(api_key_input or None)
except Exception as e:
    st.error(f"Failed to initialize Gemini client: {e}")
    st.stop()

# ---------------------------------------------------------
# Session state - conversation history
# ---------------------------------------------------------
if "conversation" not in st.session_state:
    st.session_state.conversation = []  # list of {"role": "user"/"model", "parts": [{"text": ...}]}

# ---------------------------------------------------------
# Render chat history
# ---------------------------------------------------------
for turn in st.session_state.conversation:
    display_role = "user" if turn["role"] == "user" else "assistant"
    with st.chat_message(display_role):
        st.markdown(turn["parts"][0]["text"])

# ---------------------------------------------------------
# Chat function (mirrors the notebook's `chat()` logic)
# ---------------------------------------------------------
def chat(user_message: str) -> str:
    # Add user's message to conversation
    st.session_state.conversation.append(
        {"role": "user", "parts": [{"text": user_message}]}
    )

    try:
        # Send the complete conversation to Gemini
        response = client.models.generate_content(
            model=model_name,
            contents=st.session_state.conversation,
        )

        reply = response.text

        # Add Gemini's response to conversation
        st.session_state.conversation.append(
            {"role": "model", "parts": [{"text": reply}]}
        )

        return reply

    except Exception as e:
        error_reply = f"Sorry! Something went wrong: {e}"
        st.session_state.conversation.append(
            {"role": "model", "parts": [{"text": error_reply}]}
        )
        return error_reply


# ---------------------------------------------------------
# Chat input
# ---------------------------------------------------------
user_message = st.chat_input("Type your message...")

if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = chat(user_message)
        st.markdown(reply)

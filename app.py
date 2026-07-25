import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

# ==========================================
# Configuration
# ==========================================

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.set_page_config(
    page_title="My Gemini Chatbot",
    page_icon="🤖",
)

# ==========================================
# Session State
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# Helper Functions
# ==========================================

def save_message(role: str, content: str):
    """Save a message into chat history."""

    st.session_state.messages.append(
        {
            "role": role,
            "content": content
        }
    )


def display_messages():
    """Display previous chat history."""

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def build_gemini_history():
    """Convert Streamlit history into Gemini format."""

    history = []

    for message in st.session_state.messages:

        history.append(
            {
                "role": "user"
                if message["role"] == "user"
                else "model",

                "parts": [
                    {
                        "text": message["content"]
                    }
                ]
            }
        )

    return history


def generate_response():

    history = build_gemini_history()

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=history
    )

    return response.text


# ==========================================
# User Interface
# ==========================================

st.title("🤖 My Gemini Chatbot")

display_messages()

prompt = st.chat_input("Ask me anything...")

if prompt:

    save_message("user", prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            reply = generate_response()

            st.markdown(reply)

    save_message("assistant", reply)
    
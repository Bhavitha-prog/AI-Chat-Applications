import os
import streamlit as st
from google import genai
from google.genai import types

# Page settings
st.set_page_config(
    page_title="AI Chat Application",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chat Application")
st.caption("Powered by Google Gemini")

# Read API key securely
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key is not configured.")
    st.info("Please configure GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

# Gemini client
client = genai.Client(api_key=api_key)

# Sidebar settings
st.sidebar.title("Settings")

system_prompt = st.sidebar.text_area(
    "System Instructions",
    value="You are a helpful AI assistant. Give clear and friendly answers."
)

temperature = st.sidebar.slider(
    "Creativity",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

max_tokens = st.sidebar.slider(
    "Maximum response length",
    min_value=256,
    max_value=4096,
    value=1024,
    step=256
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Type your message here..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                conversation = []

                for message in st.session_state.messages:
                    role = "user" if message["role"] == "user" else "model"
                    conversation.append({
                        "role": role,
                        "parts": [{"text": message["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=temperature,
                        max_output_tokens=max_tokens
                    )
                )

                answer = response.text or "No response received."
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")

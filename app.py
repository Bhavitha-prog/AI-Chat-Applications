import json
import streamlit as st
import ollama

st.set_page_config(page_title="AI Chat Application", page_icon="🤖", layout="wide")
st.title("🤖 AI Chat Application")
st.caption("A local AI chatbot powered by Ollama — no paid API key required.")

with st.sidebar:
    st.header("⚙️ Chat Settings")
    model = st.text_input("Ollama model", value="llama3.2")
    system_prompt = st.text_area(
        "Custom instructions",
        value="You are a helpful AI assistant. Give clear, accurate and simple answers.",
        height=130,
    )
    temperature = st.slider("Creativity (temperature)", 0.0, 1.5, 0.7, 0.1)
    max_tokens = st.slider("Maximum response tokens", 100, 2048, 500, 100)
    json_mode = st.checkbox("Request JSON response")
    if st.button("Clear chat history", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(st.session_state.messages)

    if json_mode:
        messages[0]["content"] += " Return a valid JSON object only."

    with st.chat_message("assistant"):
        with st.spinner("The AI is thinking..."):
            try:
                response = ollama.chat(
                    model=model.strip(),
                    messages=messages,
                    options={
                        "temperature": temperature,
                        "num_predict": max_tokens,
                    },
                    format="json" if json_mode else "",
                )
                answer = response["message"]["content"]
                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

                # Ollama reports token counts for many models; availability varies.
                prompt_tokens = response.get("prompt_eval_count")
                output_tokens = response.get("eval_count")
                if prompt_tokens is not None or output_tokens is not None:
                    st.caption(
                        f"Input tokens: {prompt_tokens or 0} | "
                        f"Output tokens: {output_tokens or 0} | "
                        f"Total: {(prompt_tokens or 0) + (output_tokens or 0)}"
                    )
                else:
                    st.caption("Token usage is not reported by this Ollama response.")
            except Exception as exc:
                st.error(
                    "Could not connect to the local AI model. Make sure Ollama is "
                    "running and that you have downloaded the selected model."
                )
                st.code(str(exc))
                st.info("In a terminal, run: ollama pull llama3.2")

# AI Chat Application (Free local version)

This project runs an AI model locally with Ollama. It does not use OpenAI API credits or require a cloud API key. Your computer's hardware runs the model.

## 1. Install Ollama
Download and install Ollama: https://ollama.com/download

## 2. Download a model
Open PowerShell or the VS Code terminal and run:
```bash
ollama pull llama3.2
```
Keep Ollama running. The first model download requires an internet connection and disk space.

## 3. Open this folder in VS Code
Open the `AI_Chat_Application` folder.

## 4. Install Python packages
```bash
python -m pip install -r requirements.txt
```

## 5. Start the chatbot
```bash
python -m streamlit run app.py
```
Streamlit will show a local address, usually http://localhost:8501. Open it in your browser.

## Features
- Chat input and AI responses
- Conversation history during the app session
- Custom system instructions
- Temperature and response-length settings
- Optional JSON-format responses
- Error messages for missing/stopped models
- Token counts when Ollama reports them

## Notes
- This version uses Ollama instead of the paid OpenAI API because the OpenAI account returned a no-credits error.
- Local inference has no per-request API charge, but uses your computer's RAM, CPU/GPU, electricity and disk space.
- Chat history is kept in Streamlit session state and is not permanently saved.
- Do not commit real secrets to GitHub.

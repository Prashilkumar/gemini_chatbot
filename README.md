# Gemini LLM Q&A App (Streamlit)

This is a simple **Q&A chatbot application** built with [Streamlit](https://streamlit.io/) and [Google Gemini](https://ai.google.dev/).  
It allows users to ask questions and get live-streamed responses from the Gemini model.

---

## 🚀 Features
- ✅ Interactive **chat interface** with Streamlit  
- ✅ Uses **Google Gemini API** (`gemini-2.5-flash-preview-05-20`)  
- ✅ **Streaming responses** for real-time experience  
- ✅ Maintains **chat history** across interactions  

---

## 🛠️ Requirements

- Python 3.10+
- A Google AI Studio / Gemini API Key

Install dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt



🔑 Setup

Clone this repository or copy the code into a new folder.

Create a .env file in the project root and add your Gemini API key:

GEMINI_API_KEY=your_api_key_here


Save the main app code in a file called chatbot.py (or similar).


▶️ Run the App

Start the Streamlit server:

streamlit run chatbot.py


Then open the provided URL (usually http://localhost:8501) in your browser.


💻 Usage

Type your question in the input box.

Press Ask the question.

The Gemini model will stream back a response in real-time.

Chat history will be displayed below the response.

📂 Project Structure
.
├── chatbot.py     # Main Streamlit application
├── .env           # Environment variables (contains GEMINI_API_KEY)
├── requirements.txt # Dependencies
├── README.md      # Project documentation



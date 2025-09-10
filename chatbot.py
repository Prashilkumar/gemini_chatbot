from dotenv import load_dotenv
load_dotenv()

import streamlit as st

import os
import google.generativeai as genai

genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Function to load gemini pro model and get response

model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')

chat = model.start_chat(history=[])


def get_gemini_response(question):
    response = chat.send_message(question,stream=True)
    return response

# initialize our streamlit app

st.set_page_config(page_title="Q&A Demo")
st.header("Gemini LLM Application")


# Initialize session state for chat history if it dosen't exist
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

user_input = st.text_area("Input:",key="input")
submit = st.button("Ask the question")

if submit and user_input:
    response = get_gemini_response(user_input)

    ## Add user query and response to session chat history
    st.session_state['chat_history'].append(('You',user_input))

    # Display streaming response
    st.subheader("The response is ")
    response_container  = st.empty()
    full_response = ""
    

    for chunk in response:
        if chunk.text:
            full_response += chunk.text
            response_container.markdown(full_response)

    # Save bot response        
    st.session_state['chat_history'].append(('Bot',full_response))

st.subheader("The Chat History is")

for role, text in st.session_state['chat_history']:
    st.write(f'{role}:**{text}')
    
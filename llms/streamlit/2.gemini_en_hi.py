# streamlit run 2.gemini_en_hi.py

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

model = init_chat_model("gemini-3.5-flash-lite", model_provider="google_genai")

st.title("English to Hindi Translator!")


# display textbox
prompt = st.text_input("Enter your english text ", "")
if len(prompt) > 0:
    response = model.invoke([SystemMessage(content="Translate english to hindi. Just give only hindi text and nothing else"),
                             HumanMessage(content = prompt)])
    st.write(response.content[0]["text"], unsafe_allow_html=True)

        
import streamlit as st
from nlp_model import analyze_sentiment
from resources import get_quote,get_music_link
from llm_response import generate_response

st.title("Mental Health")
name=st.text_input("Enter your name")
if name:
    m=st.text_area("Enter the message")
    sub=st.button("Send")
    if sub:
        anal=analyze_sentiment(m)
        st.write(anal)
        bot_reply=generate_response(m)
        st.write(bot_reply)
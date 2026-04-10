import streamlit as st
from prompts import fitness_prompt
from utils import query_llama

st.title("AI Fitness Chatbot")

user_input = st.text_input("Enter your fitness goal:")

if st.button("Get Plan"):
    if user_input:
        prompt = fitness_prompt(user_input)
        response = query_llama(prompt)
        st.write(response)
    else:
        st.write("Please enter a goal.")
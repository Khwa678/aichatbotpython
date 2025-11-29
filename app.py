# main.py

import streamlit as st
import datetime
from chatbot import getResponseOfBot  # import function from chatbot.py

st.title("🤖 Rule-Based Chatbot")

# Greeting based on time
presentHour = datetime.datetime.now().hour
if presentHour < 12:
    greet = "Good Morning bro!"
elif presentHour < 18:
    greet = "Good Afternoon bro!"
else:
    greet = "Good Evening bro!"

st.write(greet)
st.write("Namaste! Welcome to rule based chatbot")
st.write("Ask me basic questions bro 😊")

# Input box
user_input = st.text_input("Enter your question bro:")

# Display response
if user_input:
    reply = getResponseOfBot(user_input)
    st.write("### 💬 Chatbot says:")
    st.info(reply)

    if "bye" in user_input.lower():
        st.success("Chatbot ended the conversation 👋")

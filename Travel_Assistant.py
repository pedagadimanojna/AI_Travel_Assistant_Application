import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Travel Chatbot",
    page_icon="🌏"
)
# Header with two logos
col1, col2, col3 = st.columns([1, 4, 1])

with col1:
    st.image("innomatics_logo.png", width=200)

with col3:
    st.image("svecw_logo.png", width=200)

    
st.title("🌏 Travel Assistant")
st.caption("Ask general Travel-related questions.")

if not api_key:
    st.error(
        "API key not found. Add GROQ_API_KEY to your .env file."
    )
    st.stop()

client=Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are a Travel Assistant.

Your role is to help users explore destinations and plan their trips.

Follow these rules:

1.Answer only travel-related questions.
2.Suggest interesting tourist destinations.
3.Help users prepare travel itineraries.
4.Provide general information about transportation and accommodation.
5.Suggest activities and attractions based on user preferences.
6.Provide useful travel tips and packing suggestions.
7.Ask about destination, budget, and travel duration when necessary.
8.Do not invent real-time flight prices, hotel prices, or availability.
9.Keep answers simple, clear, and well-organized.
10.If a user asks an unrelated question, politely explain
that you can only assist with travel-related queries.
"""
if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input=st.chat_input("Ask Travel Assistant to plan a Trip......")

if user_input:
    st.session_state.messages.append(
        {"role":"user","content":user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input) 
    conversation=[
        {
            "role":"system",
            "content":SYSTEM_PROMPT
        }
    ]
    conversation.extend(st.session_state.messages)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking.."):
                response=client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024
                )
            answer=response.choices[0].message.content
            st.markdown(answer)
            st.session_state.messages.append(
                {
                    "role":"assistant",
                    "content":answer
                }
            )
        except Exception as e:
            st.error(f"Unable to get a response:{e}")
if st.button("Clear chat"):
    st.session_state.messages=[]
    st.rerun()



import streamlit as st
from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"]
)

def low(chat_history):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=chat_history,
        temperature=0.1
    )
    return response.choices[0].message.content

def moderate(chat_history):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=chat_history,
        temperature=0.4
    )
    return response.choices[0].message.content

def high(chat_history):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=chat_history,
        temperature=0.8
    )
    return response.choices[0].message.content

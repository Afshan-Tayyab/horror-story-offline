import streamlit as st
from google import genai
import os

from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("API key not found. Add it to .env or Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

st.title("🕷️ Tiny Horror Story Generator")
user_input = st.text_input("Enter a setting, object, or character:")

if st.button("Generate Horror Story") and user_input.strip():
    prompt = f"Write a short, scary 2–3 sentence horror story about: {user_input}"
    response = client.models.generate_content(model="gemini-1.5-flash", contents=prompt)
    st.subheader("Your Tiny Horror Story")
    st.write(response.text)
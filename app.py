import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Streamlit UI
st.title("🕷️ Tiny Horror Story Generator")
st.write("Enter a setting, object, or character and get a short horror story!")

user_input = st.text_input("Your input (e.g., haunted forest, old doll)")

if st.button("Generate Horror Story"):
    prompt = f"Write a short, scary 2–3 sentence horror story about: {user_input}"
    
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    
    st.subheader("Your Tiny Horror Story")
    st.write(response.text)
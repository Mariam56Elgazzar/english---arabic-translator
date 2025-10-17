import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() 
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("BASE_URL")
)

def translate_text(text):
    prompt = f"Translate the following text to Arabic if it's English, or to English if it's Arabic:\n\n{text}"
    model_to_use = "DeepSeek-V3-0324"
    response = client.chat.completions.create(
        model=model_to_use,
        messages=[
            {"role": "system", "content": "You are a professional translator."},
            {"role": "user", "content": prompt}
        ]
        
    )
    return response.choices[0].message.content

st.title("Translator (English ↔ Arabic)")
text = st.text_area("Enter text:")
if st.button("Translate"):
    if text:
        translation = translate_text(text)
        st.success(translation)

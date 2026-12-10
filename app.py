
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

st.set_page_config(
    page_title="AI Study Notes Generator",
    page_icon="📚",
    layout="centered"
)

st.title("📚 AI Study Notes & Quiz Generator")
st.write("Enter a topic to generate study notes and a quiz.")

topic = st.text_input("Enter your study topic")

if st.button("Generate Notes and Quiz"):

    if not topic.strip():
        st.warning("Please enter a topic first.")

    else:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error("API key not found. Check your .env file.")

        else:
            try:
                client = Groq(api_key=api_key)

                with st.spinner("Generating your study material..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are a helpful educational assistant. "
                                    "Create accurate, beginner-friendly study notes "
                                    "and exactly five multiple-choice questions. "
                                    "Give four options for each question and an "
                                    "answer key at the end."
                                )
                            },
                            {
                                "role": "user",
                                "content": (
                                    f"Create short study notes and five MCQs "
                                    f"about: {topic}. Use clear headings."
                                )
                            }
                        ],
                        temperature=0.5
                    )

                result = response.choices[0].message.content

                st.success("Study material generated successfully!")
                st.markdown(result)

            except Exception as e:
                st.error("Unable to generate content. Please try again.")
                st.caption(str(e))

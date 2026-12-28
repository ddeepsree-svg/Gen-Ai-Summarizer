
import streamlit as st

from prompts import create_notes_prompt, create_quiz_prompt

st.set_page_config(
    page_title="Gen AI Summarizer",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Gen AI Summarizer")
st.write("Summarize your transcript and generate quiz questions.")

uploaded_file = st.file_uploader(
    "Upload your transcript file",
    type=["txt"]
)

if uploaded_file is not None:
    transcript = uploaded_file.read().decode("utf-8")

    st.success("Transcript uploaded successfully!")

    if st.button("Generate Notes"):
        notes_prompt = create_notes_prompt(transcript)
        st.subheader("Generated Notes Prompt")
        st.write(notes_prompt)

    if st.button("Generate Quiz"):
        quiz_prompt = create_quiz_prompt(transcript)
        st.subheader("Generated Quiz Prompt")
        st.write(quiz_prompt)

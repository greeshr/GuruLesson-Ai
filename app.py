import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = genai.Client(api_key="AIzaSyC8k4iIDGOAAvdMoT1Yla2fYzQq6I_cCGQ")

st.set_page_config(page_title="Guru Lesson AI", layout="wide")

st.title("Guru Lesson AI - The Lesson Planner")

subject = st.text_input("Subject")
grade = st.text_input("Grade Level")
topic = st.text_input("Topic")
duration = st.text_input("Duration (minutes)")
difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard"])
board = st.selectbox("Board", ["CBSE", "ICSE", "State Board"])

if st.button("Generate Lesson Plan"):
    prompt = f"""
    Generate a structured lesson plan aligned with {board} curriculum.

    Subject: {subject}
    Grade: {grade}
    Topic: {topic}
    Duration: {duration} minutes
    Difficulty: {difficulty}

    Include:
    - Learning Objectives aligned with Bloom’s Taxonomy
    - Curriculum Mapping
    - Time-Segmented Teaching Flow
    - Interactive Activity
    - Real-world Example
    - Assessment Questions with Answer Key
    - Homework
    """

model = genai.GenerativeModel("gemini-1.5-flash")

response = model.generate_content(prompt)

st.markdown(response.text)
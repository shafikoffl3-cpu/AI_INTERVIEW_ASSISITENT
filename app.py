import streamlit as st
from groq import Groq
st.set_page_config(page_title ="AI_INTERVIEW_ASSIST")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Developed by SHAFEEEE")
role = st.selectbox("Job role"["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])

if st.button("Generate response"):

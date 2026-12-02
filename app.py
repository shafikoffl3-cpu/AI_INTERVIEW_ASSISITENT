import streamlit as st
from groq import Groq
st.set_page_config(page_title ="AI_INTERVIEW_ASSIST")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Developed by SHAFEEEE")
role = st.selectbox("job role", ["python developer", "java developer", "Data Analyst", "Full Stack Developer"])
key = st.secrets["grok_api_key"]
client = Groq(api_key = key)
prompt ="Generate 5 interview Questions for the role of " + role
if st.button("Generate response"):
    response = client.chat.completions.create(
        model="openai/gpt-oss-safeguard-20b",
        messages = [
        {
            "role" : "system",
            "content" : "You are an 25 Experienced Techincal Interviewer ."
        },
        {
            "role" : "user",
            "content" : prompt
        }
    ],temperature = 0.7,
    max_tokens=1000
)
    output = response.choices[0].message.content
    st.written(output)

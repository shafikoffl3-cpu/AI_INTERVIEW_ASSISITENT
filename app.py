
import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_INTERVIEW_ASSIST")

st.title("AI INTERVIEW ASSISTANT")
st.caption("Developed by SHAFEEEE")

role = st.selectbox(
    "Job Role",
    ["Python Developer", "Java Developer",
     "Data Analyst", "Full Stack Developer"]
)

key = st.secrets["grok_api_key"]

client = Groq(api_key=key)

prompt = "Generate 5 interview questions for the role of " + role


if st.button("Generate Response"):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-safeguard-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are an experienced technical interviewer."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=1000
        )

        output = response.choices[0].message.content
        st.success("Questions generated successfully!")
        st.write(output)

    except Exception as e:
        st.error(f"Error: {e}")


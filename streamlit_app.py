"""
AI Career Coach - Streamlit UI
================================
Get a personalized AI career roadmap based on your profile, skills, and goals.
Ask follow-up questions with full conversation memory.
Built with Groq API + LLaMA 3.1

Author: Vasavi Parla
GitHub: https://github.com/vasavivas
"""

import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Career Coach", page_icon="🎯", layout="wide")


@st.cache_resource(show_spinner=False)
def get_client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_initial_advice(profile):
    client = get_client()
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        messages=[
            {
                "role": "system",
                "content": """You are an expert AI career coach specializing in helping
developers transition into AI Engineering roles.
Give specific, actionable advice. Be encouraging but realistic.
Always structure your response with these exact sections:
1. PROFILE ASSESSMENT
2. ARE YOU ON THE RIGHT TRACK?
3. TOP 3 SKILLS TO FOCUS ON (with specific resources)
4. PROJECTS TO BUILD (2-3 specific project ideas)
5. REALISTIC TIMELINE
6. SALARY EXPECTATION (based on location)
7. MOTIVATIONAL MESSAGE""",
            },
            {
                "role": "user",
                "content": f"""Please give me a complete career roadmap based on my profile:

Name: {profile['name']}
Current Role: {profile['current_role']}
Experience: {profile['years']} years
Current Skills: {profile['skills']}
Target Role: {profile['target_role']}
Timeline: {profile['timeline']}
Location: {profile['location']}
Education: {profile['education']}

Give me honest, specific advice for my exact situation.""",
            },
        ],
    )
    return response.choices[0].message.content


def ask_followup(question, profile, conversation_history):
    client = get_client()
    conversation_history.append({"role": "user", "content": question})

    messages = [
        {
            "role": "system",
            "content": f"""You are an AI career coach helping {profile['name']}.
Their profile: {profile['years']} years exp, skills: {profile['skills']},
target: {profile['target_role']}, location: {profile['location']}.
Give specific, actionable advice based on their profile.""",
        }
    ]
    messages.extend(conversation_history)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        messages=messages,
    )
    answer = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": answer})
    return answer


# ---------------------------- UI ----------------------------

st.title("🎯 AI Career Coach")
st.caption("Get a personalized AI career roadmap — powered by Groq LLaMA 3.1")

with st.sidebar:
    if not os.getenv("GROQ_API_KEY"):
        st.warning("Set GROQ_API_KEY in your .env file to run this app.")
    st.markdown("**What it does:**")
    st.markdown(
        "- Analyzes your profile\n"
        "- Generates a personalized roadmap\n"
        "- Remembers conversation for follow-ups\n"
        "- Realistic timeline & salary expectations"
    )
    st.markdown("---")
    st.markdown("**Tech Stack:** Python · Groq API · LLaMA 3.1 · Prompt Engineering")
    st.markdown("[GitHub Repo](https://github.com/vasavivas/ai-career-coach)")
    st.markdown("Built by **Vasavi Parla** | [LinkedIn](https://www.linkedin.com/in/vasavi-parla-059a6aa0)")


    if st.button("🔄 Start Over"):
        for key in ["advice", "profile", "conversation_history"]:
            st.session_state.pop(key, None)
        st.rerun()

if "advice" not in st.session_state:
    st.subheader("Tell me about yourself")
    with st.form("profile_form"):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Your name", value="Developer")
            years = st.text_input("Years of experience", value="0")
            current_role = st.text_input("Current role", value="Developer")
            education = st.text_input("Education", value="Not specified")
        with c2:
            skills = st.text_input("Current skills (comma separated)", value="")
            target_role = st.text_input("Target AI role", value="AI Engineer")
            timeline = st.text_input("Timeline to get job (e.g. 2 months)", value="3 months")
            location = st.text_input("Location (for salary context)", value="India")

        submitted = st.form_submit_button("🎯 Get My Career Roadmap", type="primary", use_container_width=True)

    if submitted:
        if not os.getenv("GROQ_API_KEY"):
            st.error("❌ GROQ_API_KEY not set. Add it to your .env file.")
        else:
            profile = {
                "name": name or "Developer",
                "years": years or "0",
                "current_role": current_role or "Developer",
                "skills": skills or "Not specified",
                "target_role": target_role or "AI Engineer",
                "timeline": timeline or "3 months",
                "location": location or "India",
                "education": education or "Not specified",
            }
            with st.spinner("⏳ Analyzing your profile..."):
                advice = get_initial_advice(profile)

            st.session_state.profile = profile
            st.session_state.advice = advice
            st.session_state.conversation_history = [
                {"role": "user", "content": f"Give me career advice. My profile: {profile}"},
                {"role": "assistant", "content": advice},
            ]
            st.rerun()

else:
    profile = st.session_state.profile
    st.subheader(f"📍 Career Roadmap for {profile['name']}")
    st.markdown(st.session_state.advice)

    st.download_button(
        "💾 Save Roadmap as .txt",
        data=(
            f"AI Career Advice for {profile['name']}\n"
            f"{'=' * 55}\n\n"
            f"Profile:\n"
            + "".join(f"  {k.title()}: {v}\n" for k, v in profile.items())
            + f"\n{'=' * 55}\n\nCAREER ADVICE:\n\n{st.session_state.advice}"
        ),
        file_name=f"career_advice_{profile['name'].replace(' ', '_').lower()}.txt",
        mime="text/plain",
    )

    st.markdown("---")
    st.subheader("💬 Ask follow-up questions")
    st.caption("I remember your full profile and advice above.")

    if "chat_display" not in st.session_state:
        st.session_state.chat_display = []

    for msg in st.session_state.chat_display:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask a follow-up question...")
    if question:
        st.session_state.chat_display.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                answer = ask_followup(question, profile, st.session_state.conversation_history)
                st.markdown(answer)

        st.session_state.chat_display.append({"role": "assistant", "content": answer})

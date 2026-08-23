import streamlit as st
import os
import time
from openai import OpenAI
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
# ==============================
# AI IELTS SELF-STUDY COACH
# ==============================

st.set_page_config(
    page_title="AI IELTS Learning Coach",
    page_icon="🎓",
    layout="wide"
)

# ---------- TITLE ----------
st.title("🎓 AI IELTS Self-Study Coach")
st.write("Your personal AI-powered IELTS learning assistant")

# ---------- SIDEBAR ----------
st.sidebar.header("👤 Student Profile")
language = st.selectbox(
    "🌐 Ngôn ngữ hướng dẫn",
    ["🇻🇳 Tiếng Việt", "🇬🇧 English"]
)
if language == "🇻🇳 Tiếng Việt":
    language_instruction = """
Explain instructions and feedback in Vietnamese.
Keep IELTS questions, examples, vocabulary and model answers in English.
"""
else:
    language_instruction = """
Use English for instructions and feedback.
"""
name = st.sidebar.text_input("Your name", "Student")

current_band = st.sidebar.selectbox(
    "Current IELTS Band",
    [4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0]
)

target_band = st.sidebar.selectbox(
    "Target IELTS Band",
    [5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0]
)

study_time = st.sidebar.selectbox(
    "Daily study time",
    ["30 minutes", "45 minutes", "60 minutes", "90 minutes", "120 minutes"]
)

st.sidebar.success("Profile saved!")

# ---------- DASHBOARD ----------
st.header("📊 IELTS Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🎧 Listening", "5.0")

with col2:
    st.metric("📖 Reading", "5.0")

with col3:
    st.metric("✍️ Writing", "4.5")

with col4:
    st.metric("🗣️ Speaking", "4.5")

st.divider()

# ---------- AI COACH ----------
st.header("🤖 AI Study Coach")

question = st.text_area(
    "What do you want to study today?",
    placeholder="Example: Help me improve my IELTS Speaking..."
)

if st.button("🚀 Start Learning", use_container_width=True):

    if question.strip() == "":
        st.warning("Please enter what you want to learn.")

    else:
        st.success("Great! Let's start learning.")

        st.subheader("🎯 Today's Mission")

        st.write(
            f"""
            **Student:** {name}

            **Current IELTS Band:** {current_band}

            **Target IELTS Band:** {target_band}

            **Study Time:** {study_time}

            **Today's Goal:** {question}
            """
        )

        st.subheader("🤖 AI Coach")

        prompt = f"""
You are an expert IELTS teacher and personal learning coach.

Student:
Name: {name}
Current IELTS band: {current_band}
Target IELTS band: {target_band}
Daily study time: {study_time}

Student request:
{question}

Create a personalized IELTS lesson.

The lesson must:

1. Identify the IELTS skill.
2. Teach one important concept.
3. Give a short practice exercise.
4. Give useful vocabulary.
5. Give useful grammar.
6. Explain common mistakes.
7. Give a retry exercise.
8. Give a short review.

If this is IELTS Speaking:

- Ask IELTS-style questions.
- Ask ONE question at a time.
- Let the student answer before giving feedback.
- Evaluate:
  - Fluency and Coherence
  - Lexical Resource
  - Grammar
  - Pronunciation
- Give an estimated band score.
- Correct important mistakes.
- Show a better version of the student's answer.

Make the lesson achievable within {study_time}.

Use simple English appropriate for the student's level.
Be encouraging but honest.
"""
input_prompt = f"""
You are an IELTS English coach.
{language_instruction}
Student name: {name}
Current IELTS band: {current_band}
Target IELTS band: {target_band}
Study time: {study_time}

Today's goal:
{question}

Create a practical IELTS lesson for this student.IMPORTANT LANGUAGE RULES:
- Explain instructions and feedback in Vietnamese.
- Keep IELTS questions, examples, vocabulary, and model answers in English.
- Use simple Vietnamese explanations suitable for a student.
- When correcting an English answer, explain the mistake in Vietnamese.
- Always show the corrected English sentence.
Include:
1. Learn
2. Practice
3. Feedback
4. Retry
5. Review
Use simple English appropriate for the student's level."""
try:
    response = None
    last_error = None

    for attempt in range(3):
        try:
            response = client.chat.completions.create(
                model="gemini-3.7-flash",
                messages=[
                    {
                        "role": "user",
                        "content": input_prompt
                    }
                ]
            )
            break

        except Exception as e:
            last_error = e

            if "503" in str(e) or "UNAVAILABLE" in str(e):
                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
                else:
                    raise
            else:
                raise

    if response:
        st.write(response.choices[0].message.content)
except Exception as e:
    st.error(f"AI connection error: {e}")

except Exception as e:
    st.error(f"AI connection error: {e}")

except Exception as e:
    st.error(f"AI connection error: {e}")
# ---------- SKILLS ----------
st.divider()

st.header("📚 IELTS Skills")

skill = st.selectbox(
    "Choose a skill",
    [
        "🎧 Listening",
        "📖 Reading",
        "✍️ Writing",
        "🗣️ Speaking",
        "🧠 Vocabulary",
        "📐 Grammar"
    ]
)

if skill == "🎧 Listening":
    st.info("Listening training will be added in the next version.")

elif skill == "📖 Reading":
    st.info("Reading training will be added in the next version.")

elif skill == "✍️ Writing":
    st.info("Writing correction will be added in the next version.")

elif skill == "🗣️ Speaking":
    st.info("Speaking practice will be added in the next version.")

elif skill == "🧠 Vocabulary":
    st.info("Vocabulary trainer will be added in the next version.")

elif skill == "📐 Grammar":
    st.info("Grammar trainer will be added in the next version.")

# ---------- FOOTER ----------
st.divider()

st.caption(
    "AI IELTS Learning Coach • Learn → Practice → Feedback → Review"
)
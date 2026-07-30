import os
import re
import time
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

TOTAL_QUESTIONS = 5

st.set_page_config(
    page_title="AI Interview Assistant | 5-Question Session",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- Aesthetic & User-Friendly Design System ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    color: #F1F5F9;
}

/* Deep Mesh Gradient Background */
.stApp {
    background: radial-gradient(circle at 0% 0%, rgba(99, 102, 241, 0.15) 0%, transparent 40%),
                radial-gradient(circle at 100% 0%, rgba(56, 189, 248, 0.12) 0%, transparent 40%),
                radial-gradient(circle at 50% 100%, rgba(168, 85, 247, 0.12) 0%, transparent 50%),
                #0B0F19 !important;
    background-attachment: fixed !important;
}

/* Header & Hero Section */
.hero-wrapper {
    text-align: center;
    padding: 1.5rem 0 1.5rem 0;
}

.brand-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 14px;
    border-radius: 9999px;
    font-family: 'Outfit', sans-serif;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(56, 189, 248, 0.2));
    color: #38BDF8;
    border: 1px solid rgba(56, 189, 248, 0.3);
    box-shadow: 0 0 15px rgba(56, 189, 248, 0.15);
    margin-bottom: 0.75rem;
}

.main-title {
    font-family: 'Outfit', sans-serif;
    font-size: 2.25rem;
    font-weight: 800;
    background: linear-gradient(135deg, #FFFFFF 0%, #CBD5E1 50%, #818CF8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.03em;
    margin-bottom: 0.5rem;
    line-height: 1.2;
}

.hero-subtitle {
    color: #94A3B8;
    font-size: 1rem;
    font-weight: 400;
    max-width: 600px;
    margin: 0 auto 1rem auto;
    line-height: 1.5;
}

/* Glassmorphism Cards */
.aesthetic-card {
    background: rgba(18, 24, 38, 0.75);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 1.75rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: 'Outfit', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 1.25rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background: linear-gradient(135deg, #6366F1, #38BDF8);
    color: #FFFFFF;
    font-size: 0.85rem;
    font-weight: 800;
    margin-right: 10px;
}

/* Custom Styled Inputs & Selectboxes */
.input-group-label {
    font-size: 0.825rem;
    font-weight: 600;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.5rem;
}

div[data-baseweb="select"] > div {
    background: rgba(11, 15, 25, 0.8) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    color: #F8FAFC !important;
}

.stTextArea textarea {
    background: rgba(11, 15, 25, 0.85) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 14px !important;
    color: #F8FAFC !important;
    font-size: 0.95rem !important;
    padding: 1rem !important;
}

.stTextArea textarea:focus {
    border-color: #6366F1 !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.25), 0 0 20px rgba(99, 102, 241, 0.2) !important;
}

/* Buttons */
.stButton button {
    background: linear-gradient(135deg, #6366F1 0%, #3B82F6 50%, #0EA5E9 100%) !important;
    color: #FFFFFF !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.5rem !important;
    box-shadow: 0 4px 20px rgba(99, 102, 241, 0.4) !important;
    width: 100% !important;
}

.stButton button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.6), 0 0 20px rgba(14, 165, 233, 0.4) !important;
}

/* Task Container Display */
.task-highlight-box {
    background: rgba(11, 15, 25, 0.75);
    border: 1px solid rgba(99, 102, 241, 0.25);
    border-left: 4px solid #6366F1;
    border-radius: 12px;
    padding: 1.25rem;
    margin: 1rem 0;
}

.task-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 0.5rem;
}

.task-desc {
    font-size: 1.05rem;
    color: #E2E8F0;
    line-height: 1.6;
}

/* Status Pills & Tags */
.status-tag {
    display: inline-flex;
    align-items: center;
    padding: 4px 12px;
    border-radius: 9999px;
    font-size: 0.775rem;
    font-weight: 700;
    letter-spacing: 0.03em;
    background: rgba(56, 189, 248, 0.12);
    color: #38BDF8;
    border: 1px solid rgba(56, 189, 248, 0.3);
}

.status-tag-amber {
    background: rgba(251, 191, 36, 0.12);
    color: #FBBF24;
    border-color: rgba(251, 191, 36, 0.3);
}

.status-tag-emerald {
    background: rgba(52, 211, 153, 0.12);
    color: #34D399;
    border-color: rgba(52, 211, 153, 0.3);
}

div[data-testid="stMetricValue"] {
    font-family: 'Outfit', sans-serif !important;
    color: #38BDF8 !important;
    font-weight: 800 !important;
    font-size: 2rem !important;
}

.char-counter {
    font-size: 0.75rem;
    color: #64748B;
    text-align: right;
    margin-top: 6px;
}
</style>
""", unsafe_allow_html=True)

# --- Hero Header ---
st.markdown("""
<div class="hero-wrapper">
    <div class="brand-badge">⚡ 5-QUESTION INTERVIEW SIMULATOR</div>
    <div class="main-title">AI Interviewer & Comprehensive Assessor</div>
    <div class="hero-subtitle">Complete a structured 5-question technical & scenario interview session and receive an in-depth performance evaluation report.</div>
</div>
""", unsafe_allow_html=True)

# --- Backend API Key Resolution ---
env_key_1 = os.getenv("GOOGLE_API_KEY")
env_key_2 = os.getenv("GOOGLE_API_KEY_2")

with st.sidebar:
    st.markdown('<div class="card-header" style="border:none; padding:0; margin-bottom:1rem;">System Settings</div>', unsafe_allow_html=True)
    st.markdown('<div class="input-group-label">API Key Override</div>', unsafe_allow_html=True)
    user_key_input = st.text_input(
        "API Key Override",
        type="password",
        placeholder="Paste backup API Key...",
        label_visibility="collapsed"
    )
    if user_key_input.strip():
        st.markdown('<div class="status-tag status-tag-emerald">Custom Key Active</div>', unsafe_allow_html=True)

active_keys = []
if user_key_input.strip():
    active_keys.append(user_key_input.strip())
if env_key_1 and env_key_1.strip() and env_key_1 != "YOUR_GEMINI_API_KEY_HERE":
    active_keys.append(env_key_1.strip())
if env_key_2 and env_key_2.strip() and env_key_2 != "YOUR_GEMINI_API_KEY_HERE":
    active_keys.append(env_key_2.strip())

if not active_keys:
    st.error("API Key Configuration Error: GOOGLE_API_KEY variable is missing. Add your API key to .env or paste it into the sidebar.")
    st.stop()

def safe_generate_content(prompt):
    """
    Safely execute content generation with key rotation, retries for 429 quota limits,
    and fallback switching across supported Gemini models.
    """
    candidate_models = [
        "gemini-3.6-flash",
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-flash-latest"
    ]
    
    last_error = None

    for key_idx, current_key in enumerate(active_keys):
        try:
            genai.configure(api_key=current_key)
        except Exception as config_err:
            last_error = config_err
            continue

        for model_name in candidate_models:
            for attempt in range(2):
                try:
                    m = genai.GenerativeModel(model_name)
                    res = m.generate_content(prompt)
                    return res.text
                except Exception as e:
                    err_str = str(e).lower()
                    last_error = e
                    if "429" in err_str or "quota" in err_str or "resourceexhausted" in err_str:
                        time.sleep(1.5 * (attempt + 1))
                    else:
                        break

    err_msg = str(last_error)
    if "429" in err_msg.lower() or "quota" in err_msg.lower() or "resourceexhausted" in err_msg.lower():
        raise RuntimeError(
            "API Rate Limit / Quota Exceeded (429): Google Gemini API quota limit reached. "
            "Enter a new API Key in the left sidebar 'API Key Override' field, or wait 60 seconds."
        )
    else:
        raise last_error

# --- Initialize Session State ---
if "interview_active" not in st.session_state:
    st.session_state.interview_active = False
if "current_q_index" not in st.session_state:
    st.session_state.current_q_index = 0
if "questions" not in st.session_state:
    st.session_state.questions = []
if "answers" not in st.session_state:
    st.session_state.answers = []
if "final_review" not in st.session_state:
    st.session_state.final_review = None

# --- Step 1: Interview Setup Card ---
if not st.session_state.interview_active:
    st.markdown("""
    <div class="aesthetic-card">
        <div class="card-header">
            <div><span class="step-number">1</span>Configure 5-Question Interview Session</div>
            <span class="status-tag">Setup Stage</span>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="input-group-label">Target Role / Domain</div>', unsafe_allow_html=True)
        domain_role = st.selectbox(
            "Target Domain / Role",
            [
                "Software Engineering (Backend/Frontend)",
                "Data Science & Machine Learning",
                "DevOps & Cloud Systems",
                "Product & Project Management",
                "HR & Talent Management"
            ],
            label_visibility="collapsed"
        )

    with col2:
        st.markdown('<div class="input-group-label">Interview Style</div>', unsafe_allow_html=True)
        format_type = st.selectbox(
            "Interview Style",
            [
                "Mixed Practical & Conceptual",
                "Practical Coding & Technical Tasks",
                "Behavioral & Situational Scenarios"
            ],
            label_visibility="collapsed"
        )

    with col3:
        st.markdown('<div class="input-group-label">Difficulty Complexity</div>', unsafe_allow_html=True)
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Easy", "Medium", "Hard"],
            index=1,
            label_visibility="collapsed"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Start 5-Question Interview Session", use_container_width=True):
        with st.spinner("Initializing interview session and generating Question 1..."):
            prompt = f"""
Generate Question 1 of 5 for a {difficulty}-level interview for a {domain_role} position ({format_type} style).
Provide a clear, realistic interview question or practical scenario task.
Format output strictly:
[QUESTION]: The question or task statement.
"""
            try:
                raw_q = safe_generate_content(prompt)
                q_match = re.search(r"\[QUESTION\]:\s*([\s\S]*?)$", raw_q)
                q1 = q_match.group(1).strip() if q_match else raw_q.strip()

                st.session_state.interview_active = True
                st.session_state.current_q_index = 1
                st.session_state.questions = [q1]
                st.session_state.answers = []
                st.session_state.domain_role = domain_role
                st.session_state.format_type = format_type
                st.session_state.difficulty = difficulty
                st.session_state.final_review = None
                st.rerun()
            except Exception as e:
                st.error(f"Initialization Error: {e}")

    st.markdown('</div>', unsafe_allow_html=True)

# --- Step 2: Active 5-Question Loop ---
elif st.session_state.interview_active and st.session_state.current_q_index <= TOTAL_QUESTIONS:
    q_num = st.session_state.current_q_index
    role_meta = st.session_state.domain_role
    diff_meta = st.session_state.difficulty
    
    st.markdown("""
    <div class="aesthetic-card">
        <div class="card-header">
            <div><span class="step-number">2</span>Live Interview Session</div>
            <span class="status-tag status-tag-emerald">Question {} of {}</span>
        </div>
    """.format(q_num, TOTAL_QUESTIONS), unsafe_allow_html=True)

    # Progress bar
    progress_val = float(q_num) / TOTAL_QUESTIONS
    st.progress(progress_val)
    st.markdown(f'<div class="status-tag">{role_meta}</div> &nbsp; <div class="status-tag">{diff_meta} Complexity</div>', unsafe_allow_html=True)

    current_q_text = st.session_state.questions[q_num - 1]
    
    st.markdown(f"""
    <div class="task-highlight-box">
        <div class="task-title">Question {q_num} of {TOTAL_QUESTIONS}</div>
        <div class="task-desc">{current_q_text}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="input-group-label" style="margin-top: 1.5rem;">Your Response / Answer</div>', unsafe_allow_html=True)
    user_answer = st.text_area(
        f"Answer for Question {q_num}",
        height=180,
        placeholder="Type your response or solution here...",
        label_visibility="collapsed",
        key=f"ans_input_{q_num}"
    )

    char_len = len(user_answer)
    st.markdown(f'<div class="char-counter">{char_len} characters typed</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    btn_label = "Submit Answer & Proceed to Next Question" if q_num < TOTAL_QUESTIONS else "Submit Final Answer & Generate Complete Review"

    col_btn1, col_btn2 = st.columns([3, 1])
    with col_btn1:
        if st.button(btn_label, use_container_width=True):
            if not user_answer.strip():
                st.warning("Please enter your answer before proceeding.")
            else:
                st.session_state.answers.append(user_answer.strip())

                if q_num < TOTAL_QUESTIONS:
                    with st.spinner(f"Recording answer and generating Question {q_num + 1}..."):
                        # Contextual prompt for next question
                        prev_context = "\n".join([f"Q{i+1}: {st.session_state.questions[i]}\nA{i+1}: {st.session_state.answers[i]}" for i in range(len(st.session_state.answers))])
                        prompt_next = f"""
You are conducting a {TOTAL_QUESTIONS}-question interview for a candidate applying for {role_meta} at {diff_meta} level.
Previous Questions & Candidate Answers:
{prev_context}

Generate Question {q_num + 1} of {TOTAL_QUESTIONS}. Make it distinct and covering another key aspect of {role_meta}.
Format output strictly:
[QUESTION]: The question statement.
"""
                        try:
                            raw_next = safe_generate_content(prompt_next)
                            q_next_match = re.search(r"\[QUESTION\]:\s*([\s\S]*?)$", raw_next)
                            q_next = q_next_match.group(1).strip() if q_next_match else raw_next.strip()
                            
                            st.session_state.questions.append(q_next)
                            st.session_state.current_q_index += 1
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error generating Question {q_num + 1}: {e}")
                else:
                    # Final Question Answered -> Generate Comprehensive Review
                    with st.spinner("Analyzing all 5 candidate responses and compiling final performance review..."):
                        all_qa_transcript = "\n\n".join([f"Question {i+1}:\n{st.session_state.questions[i]}\nCandidate Answer {i+1}:\n{st.session_state.answers[i]}" for i in range(TOTAL_QUESTIONS)])
                        
                        review_prompt = f"""
You are a Senior Principal Interviewer evaluating a complete {TOTAL_QUESTIONS}-question interview for a {role_meta} candidate ({diff_meta} difficulty).

Full Interview Transcript:
{all_qa_transcript}

Perform a comprehensive, rigorous final review of the candidate.
Format your review strictly using these sections:
[OVERALL SCORE]: Final rating out of 10 (e.g. 8.5/10)
[QUESTION BY QUESTION EVALUATION]: Concise evaluation of Q1, Q2, Q3, Q4, and Q5.
[KEY STRENGTHS]: Top candidate strengths and standout qualities.
[AREAS FOR IMPROVEMENT]: Key knowledge gaps, missed edge cases, or weak answers.
[FINAL HIRING RECOMMENDATION]: Clear hiring recommendation and practical advice.
"""
                        try:
                            raw_review = safe_generate_content(review_prompt)
                            
                            score_m = re.search(r"\[OVERALL SCORE\]:\s*(.*)", raw_review)
                            q_eval_m = re.search(r"\[QUESTION BY QUESTION EVALUATION\]:\s*([\s\S]*?)(?=\[KEY STRENGTHS\]|\[AREAS FOR IMPROVEMENT\]|\[FINAL HIRING RECOMMENDATION\]|$)", raw_review)
                            strengths_m = re.search(r"\[KEY STRENGTHS\]:\s*([\s\S]*?)(?=\[AREAS FOR IMPROVEMENT\]|\[FINAL HIRING RECOMMENDATION\]|$)", raw_review)
                            improvement_m = re.search(r"\[AREAS FOR IMPROVEMENT\]:\s*([\s\S]*?)(?=\[FINAL HIRING RECOMMENDATION\]|$)", raw_review)
                            rec_m = re.search(r"\[FINAL HIRING RECOMMENDATION\]:\s*([\s\S]*?)$", raw_review)

                            st.session_state.final_review = {
                                "overall_score": score_m.group(1).strip() if score_m else "N/A",
                                "q_eval": q_eval_m.group(1).strip() if q_eval_m else raw_review,
                                "strengths": strengths_m.group(1).strip() if strengths_m else "",
                                "improvements": improvement_m.group(1).strip() if improvement_m else "",
                                "recommendation": rec_m.group(1).strip() if rec_m else ""
                            }
                            st.session_state.current_q_index = TOTAL_QUESTIONS + 1
                            st.rerun()
                        except Exception as e:
                            st.error(f"Review Generation Error: {e}")

    with col_btn2:
        if st.button("Reset Interview", use_container_width=True):
            st.session_state.interview_active = False
            st.session_state.current_q_index = 0
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# --- Step 3: Final Comprehensive 5-Question Review ---
if st.session_state.get("final_review"):
    review = st.session_state.final_review
    role_meta = st.session_state.get("domain_role", "Candidate")
    diff_meta = st.session_state.get("difficulty", "Standard")

    st.markdown("""
    <div class="aesthetic-card">
        <div class="card-header">
            <div><span class="step-number">3</span>5-Question Final Performance Review</div>
            <span class="status-tag status-tag-emerald">Session Completed</span>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric(label="Overall Performance Score", value=review["overall_score"])
    with col2:
        st.markdown(f'<div style="margin-top:0.75rem;"><span class="status-tag">{role_meta} ({diff_meta} Level)</span></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if review["q_eval"]:
        with st.expander("Question-by-Question Evaluation Breakdown", expanded=True):
            st.markdown(review["q_eval"])

    if review["strengths"]:
        with st.expander("Candidate Key Strengths & Standout Qualities", expanded=True):
            st.markdown(review["strengths"])

    if review["improvements"]:
        with st.expander("Knowledge Gaps & Areas for Improvement", expanded=True):
            st.markdown(review["improvements"])

    if review["recommendation"]:
        with st.expander("Final Hiring & Preparation Recommendation", expanded=True):
            st.markdown(review["recommendation"])

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Start New 5-Question Interview", use_container_width=True):
        st.session_state.interview_active = False
        st.session_state.current_q_index = 0
        st.session_state.questions = []
        st.session_state.answers = []
        st.session_state.final_review = None
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
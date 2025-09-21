# app.py

import streamlit as st
import random

st.set_page_config(page_title="Careerpulse Demo", layout="wide")
st.title("Careerpulse 🔮")
st.subheader("Your all-in-one career assistant!")

# Sidebar navigation
st.sidebar.header("Features")
feature = st.sidebar.radio("Choose a feature:", (
    "Mock Interview AI",
    "Real-Time Feedback",
    "Resume & LinkedIn Optimizer",
    "Professional Bio Generator",
    "Career Risk Analyzer",
    "Job Application Tracker",
    "Career Path Planner",
    "Offer Prediction Tool"
))

# ---------------------------
# Mock Interview AI
# ---------------------------
if feature == "Mock Interview AI":
    st.header("🎤 Mock Interview AI")
    question = random.choice([
        "Tell me about yourself.",
        "Why should we hire you?",
        "Describe a challenging situation you faced at work."
    ])
    st.write("*Sample Interview Question:*")
    st.info(question)
    answer = st.text_area("Your Answer")
    if st.button("Get AI Feedback"):
        st.success("💡 Feedback: Your answer is clear and confident! Work on adding more examples.")

# ---------------------------
# Real-Time Feedback
# ---------------------------
elif feature == "Real-Time Feedback":
    st.header("📝 Real-Time Feedback")
    text = st.text_area("Enter text (e.g., cover letter or email)")
    if st.button("Analyze"):
        st.success("✅ Feedback: Your text is professional. Minor suggestions: Improve clarity in sentences 2 and 4.")

# ---------------------------
# Resume & LinkedIn Optimizer
# ---------------------------
elif feature == "Resume & LinkedIn Optimizer":
    st.header("📄 Resume & LinkedIn Optimizer")
    uploaded_file = st.file_uploader("Upload your Resume (PDF/DOCX)")
    if uploaded_file:
        st.success(f"Your resume '{uploaded_file.name}' is ready for optimization!")
        if st.button("Optimize"):
            st.success("💼 Optimization Complete! Keywords enhanced, readability improved.")

# ---------------------------
# Professional Bio Generator
# ---------------------------
elif feature == "Professional Bio Generator":
    st.header("👤 Professional Bio Generator")
    name = st.text_input("Your Name")
    role = st.text_input("Your Current Role")
    skills = st.text_input("Key Skills (comma separated)")
    if st.button("Generate Bio"):
        bio = f"{name} is a {role} skilled in {skills}. Passionate about learning and delivering impact in every project."
        st.success("Generated Bio:")
        st.info(bio)

# ---------------------------
# Career Risk Analyzer
# ---------------------------
elif feature == "Career Risk Analyzer":
    st.header("⚠ Career Risk Analyzer")
    industry = st.selectbox("Select Industry", ["Tech", "Finance", "Healthcare", "Education"])
    experience = st.slider("Years of Experience", 0, 20, 2)
    if st.button("Analyze Risk"):
        risk = random.choice(["Low Risk", "Medium Risk", "High Risk"])
        st.success(f"Career Risk for {industry} with {experience} years: {risk}")

# ---------------------------
# Job Application Tracker
# ---------------------------
elif feature == "Job Application Tracker":
    st.header("📋 Job Application Tracker")
    jobs = st.text_area("Enter job titles applied (comma separated)")
    if st.button("Track Applications"):
        job_list = [job.strip() for job in jobs.split(",") if job.strip()]
        for job in job_list:
            status = random.choice(["Pending", "Interview Scheduled", "Rejected", "Offer Received"])
            st.write(f"{job}: {status}")

# ---------------------------
# Career Path Planner
# ---------------------------
elif feature == "Career Path Planner":
    st.header("🛤 Career Path Planner")
    current_role = st.text_input("Current Role")
    desired_role = st.text_input("Desired Role")
    if st.button("Plan Path"):
        st.success(f"Suggested path from {current_role} to {desired_role}:")
        st.write(f"{current_role} -> Upskill in relevant domain -> Gain experience -> Apply for {desired_role}")

# ---------------------------
# Offer Prediction Tool
# ---------------------------
elif feature == "Offer Prediction Tool":
    st.header("💰 Offer Prediction Tool")
    role = st.text_input("Role Applied For")
    experience = st.slider("Years of Experience", 0, 20, 2)
    if st.button("Predict Offer"):
        salary = random.randint(40000, 200000)
        st.success(f"Estimated Salary Offer for {role} with {experience} years experience: ₹{salary}/month")


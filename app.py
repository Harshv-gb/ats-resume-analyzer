import streamlit as st
import plotly.graph_objects as go
from src.parser import extract_text_from_pdf, clean_text
from src.analyzer import analyze_match

st.set_page_config(page_title="ATS Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 ATS Resume & Job Match Analyzer")
st.markdown("Evaluate how well your resume aligns with a target job description using **TF-IDF & Cosine Similarity**.")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

with col2:
    jd_input = st.text_area("Paste Job Description", height=200, placeholder="Paste the full job requirements here...")

if st.button("Analyze Match", type="primary", use_container_width=True):
    if not uploaded_file or not jd_input.strip():
        st.warning("Please upload a PDF resume and paste a job description.")
    else:
        with st.spinner("Analyzing resume against job description..."):
            raw_resume = extract_text_from_pdf(uploaded_file)
            clean_resume = clean_text(raw_resume)
            clean_jd = clean_text(jd_input)
            results = analyze_match(clean_resume, clean_jd)

        st.divider()
        score = results["score"]

        # Interactive Gauge Chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": "%"},
            title={"text": "ATS Match Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#00CC96" if score >= 60 else "#FFA15A" if score >= 35 else "#EF553B"},
                "steps": [
                    {"range": [0, 35], "color": "#2b1c1c"},
                    {"range": [35, 60], "color": "#2b261c"},
                    {"range": [60, 100], "color": "#1c2b24"},
                ],
            }
        ))
        fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
        st.plotly_chart(fig, use_container_width=True)

        # Keyword Breakdown
        k_col1, k_col2 = st.columns(2)
        with k_col1:
            st.subheader("✅ Matched Keywords")
            if results["matched"]:
                st.success(", ".join(results["matched"]))
            else:
                st.info("No strong keyword matches found.")

        with k_col2:
            st.subheader("❌ Missing High-Priority Keywords")
            if results["missing"]:
                st.error(", ".join(results["missing"]))
            else:
                st.success("Great job! You covered the top keywords.")
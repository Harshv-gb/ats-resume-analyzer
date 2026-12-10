# 📄 ATS Resume & Job Match Analyzer

A modular NLP web application built with **Python, Scikit-learn, Plotly, and Streamlit** that evaluates how well a PDF resume aligns with a target Job Description (JD) and highlights missing technical keywords.

## ✨ Key Features
- **PDF Text Extraction:** Parses multi-page PDF resumes cleanly while preserving technical symbols (`C++`, `C#`, `Node.js`).
- **Hybrid ATS Scoring Engine:** Combines **70% Keyword Coverage** and **30% Cosine Similarity** to avoid the 2-document IDF distortion common in basic TF-IDF scripts.
- **Custom HR Stop-Word Filtering:** Strips out generic job-description filler words (*"looking"*, *"join"*, *"required"*, *"collaborate"*) so only actionable skills and domain terms are scored.
- **Interactive Dashboard:** Displays a color-coded Plotly gauge chart alongside side-by-side Matched vs. Missing keyword breakdowns.

## 🛠️ Tech Stack
- **Language:** Python 3
- **Frontend:** Streamlit
- **NLP & Scoring:** Scikit-learn (`CountVectorizer`, `cosine_similarity`)
- **PDF Parsing:** `pypdf`
- **Visualization:** Plotly

## 📂 Project Structure
ats-resume-analyzer/
├── app.py                 # Streamlit UI & Plotly gauge dashboard
├── src/
│   ├── __init__.py
│   ├── parser.py          # PDF extraction & regex text cleaning
│   └── analyzer.py        # Hybrid scoring & custom stop-word filtering
├── requirements.txt
└── .gitignore

## 🚀 Run Locally

git clone [https://github.com/](https://github.com/)<your-username>/ats-resume-analyzer.git

cd ats-resume-analyzer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py


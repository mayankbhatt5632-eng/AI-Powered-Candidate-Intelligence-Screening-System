import streamlit as st
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Resume Ranking Dashboard",
    layout="wide"
)

st.title("📄 AI Resume Ranking & Shortlisting Dashboard")
st.markdown("Explainable NLP-based system to assist recruiters.")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_excel("data/power_bi_resumes_500.xlsx")

df = load_data()

# ---------------- TEXT CLEANING ----------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df["clean_resume_text"] = df["resume_text"].apply(clean_text)

# ---------------- JOB DESCRIPTION INPUT ----------------
st.subheader("🔍 Job Description")

job_desc = st.text_area(
    "Paste the job description here:",
    height=180
)

# ---------------- RANKING LOGIC ----------------
if st.button("🚀 Rank Resumes"):

    clean_job = clean_text(job_desc)

    documents = [clean_job] + df["clean_resume_text"].tolist()

    tfidf = TfidfVectorizer(
        stop_words="english",
        max_features=5000
    )

    tfidf_matrix = tfidf.fit_transform(documents)

    scores = cosine_similarity(
        tfidf_matrix[0],
        tfidf_matrix[1:]
    )[0]

    df["similarity_score"] = scores

    ranked_df = (
        df.sort_values(
            by="similarity_score",
            ascending=False
        )
        .reset_index(drop=True)
    )

    ranked_df["rank"] = ranked_df.index + 1

    # ---------------- KPI METRICS ----------------
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📄 Total Resumes",
        len(ranked_df)
    )

    col2.metric(
        "🏆 Top 10%",
        int(len(ranked_df) * 0.10)
    )

    col3.metric(
        "⚠️ Others",
        len(ranked_df) - int(len(ranked_df) * 0.10)
    )

    # ---------------- TOP TABLE ----------------
    st.subheader("🏆 Top 20 Ranked Resumes")

    st.dataframe(
        ranked_df[
            ["rank", "resume_id", "similarity_score"]
        ].head(20),
        use_container_width=True
    )
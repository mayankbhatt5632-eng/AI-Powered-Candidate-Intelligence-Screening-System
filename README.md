# AI-Powered Candidate Intelligence & Resume Ranking System

An AI-powered recruitment system that automates resume parsing, candidate profiling, and intelligent resume ranking using Natural Language Processing (NLP) and Machine Learning.

The project helps recruiters efficiently shortlist candidates by parsing resumes from multiple file formats, extracting relevant information, removing duplicate resumes, and ranking candidates based on their similarity to a job description using TF-IDF and Cosine Similarity.
---

## ✨ Key Features

- Parse resumes from PDF, DOCX, and TXT formats
- Automatically detect and remove duplicate resumes
- Extract candidate skills and work experience
- Rank candidates using TF-IDF and Cosine Similarity
- Interactive Streamlit Dashboard
- Explainable resume scoring for recruiters
- Fast and easy-to-use interface
---

## 🏗️ Project Workflow

```text
                    Raw Resume Files
              (PDF • DOCX • TXT)
                        │
                        ▼
               Resume Parsing Engine
                        │
                        ▼
              Duplicate Resume Removal
                        │
                        ▼
            Candidate Information Extraction
            • Skills
            • Experience
            • Education
                        │
                        ▼
          Structured Resume Dataset (CSV)
                        │
                        ▼
         TF-IDF Feature Vector Generation
                        │
                        ▼
        Cosine Similarity with Job Description
                        │
                        ▼
             Candidate Ranking & Scoring
                        │
                        ▼
           Interactive Streamlit Dashboard
```
---

## 🛠️ Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Framework | Streamlit |
| Machine Learning | Scikit-learn |
| Data ---

## 📂 Project Structure

```text
AI-Powered-Candidate-Intelligence-System/
│
├── data/
│   ├── final_ranked_candidates.csv
│   ├── structured_resumes.csv
│   └── power_bi_resumes_500.xlsx
│
├── notebooks/
│   └── PROJECT_UI.ipynb
│
├── raw_resumes/
│   └── 20_global_analytics_resumes/
│       ├── pdf/
│       ├── docx/
│       └── txt/
│
├── src/
│   ├── parser.py
│   ├── deduplicator.py
│   ├── feature_engineering.py
│   └── __init__.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── Mini_Project_Report.pdf
└── .gitignore
```Processing | Pandas |
| NLP Techniques | TF-IDF, Cosine Similarity |
| File Processing | PDF, DOCX, TXT Parsing |
| Development | Jupyter Notebook |
| Version Control | Git & GitHub |
---

## ⚙️ Installation

Follow these steps to install the project locally.

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/AI-Powered-Candidate-Intelligence-System.git

# Move into the project directory
cd AI-Powered-Candidate-Intelligence-System

# Install required dependencies
pip install -r requirements.txt
```
---

## 📸 Dashboard Preview

The application provides an interactive dashboard for recruiters to upload resumes, rank candidates, and analyze candidate profiles.

> **Dashboard screenshot will be added here.**
---

## 🔮 Future Improvements

- Support additional resume formats.
- Improve skill extraction using Named Entity Recognition (NER).
- Integrate Large Language Models (LLMs) for resume summarization.
- Deploy the application on Streamlit Cloud.
- Add recruiter analytics and hiring insights.
- Enable semantic search using vector embeddings.
---

## 👨‍💻 Author

**Mayank Bhatt**

MBA (Artificial Intelligence & Data Science)

Passionate about Artificial Intelligence, Business Analytics, Product Management, and Data Science.

If you found this project useful, feel free to star the repository and connect with me.
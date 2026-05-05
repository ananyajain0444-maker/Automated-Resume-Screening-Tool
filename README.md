# 🚀 Automated Resume Screening Tool

An **AI-powered Resume Screening System** that uses **Natural Language Processing (NLP)** to automatically analyze, score, and rank resumes based on a given job description.

Designed as a **real-world HR Tech / ATS (Applicant Tracking System) simulation**, this project demonstrates how companies shortlist candidates efficiently using automation.

---

## 📌 Problem Statement

Recruiters often receive **hundreds of resumes** for a single job role.
Manual screening is:

* ⏳ Time-consuming
* ❌ Inconsistent
* 📉 Inefficient

This project solves the problem by:
✔ Automatically extracting resume content
✔ Matching it with job requirements
✔ Ranking candidates based on relevance

---

## 💡 Solution Overview

This system works like a **mini ATS (Applicant Tracking System)**:

1. 📂 Load resumes
2. 📄 Read job description
3. 🧹 Clean and preprocess text
4. 🧠 Apply **TF-IDF vectorization**
5. 📊 Compute **cosine similarity**
6. 🏆 Rank candidates
7. ✅ Shortlist or reject
8. 📁 Generate visual reports

---

## ⚙️ Tech Stack

* 🐍 Python
* 📊 Pandas, NumPy
* 🤖 Scikit-learn
* 📄 pdfplumber (PDF support)
* 📝 python-docx (DOCX support)
* 📈 Matplotlib (visualizations)

---

## 📁 Project Structure

```
Automated-Resume-Screening-Tool/
│
├── data/
├── resumes/
├── src/
├── outputs/
├── images/
├── docs/
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

---

## 📸 Visual Outputs

#### 📊 Resume Score Chart

![Score Chart](images/score_chart.png)

#### 🥧 Shortlisting Distribution

![Pie Chart](images/shortlist_pie.png)

#### 📉 Score Distribution

![Distribution](images/distribution.png)

---

## 🧪 Sample Output

| Resume      | Score | Decision    |
| ----------- | ----- | ----------- |
| resume1.txt | 0.78  | Shortlisted |
| resume3.txt | 0.65  | Shortlisted |
| resume2.txt | 0.20  | Rejected    |
| resume4.txt | 0.10  | Rejected    |

---

## 🎯 Key Features

* ✅ Automated Resume Parsing
* ✅ NLP-based Matching
* ✅ TF-IDF + Cosine Similarity
* ✅ Candidate Ranking System
* ✅ Shortlisting Logic
* ✅ Visualization Charts
* ✅ Modular Code Structure

---

## 🧠 Learning Outcomes

* Natural Language Processing basics
* Information Retrieval techniques
* Similarity scoring methods
* Real-world ATS workflow
* Data preprocessing & cleaning
* Project structuring for GitHub

---

## 🔮 Future Improvements

* 🔹 Skill extraction using NLP models
* 🔹 Resume parsing for PDF/DOCX directly
* 🔹 FastAPI backend for real-time use
* 🔹 Dashboard using Streamlit / Next.js
* 🔹 Machine Learning-based ranking model

---

## 💼 Industry Relevance

This project reflects real-world systems used in:

* HR Tech Platforms
* Applicant Tracking Systems (ATS)
* Recruitment Automation Tools

---

## 👩‍💻 Author

**Ananya Jain**

---

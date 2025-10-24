---
title: Resume AI Analyzer
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.29.0
app_file: ui/app_futuristic.py
pinned: false
license: mit
---

# 🤖 Resume AI Analyzer

An AI-powered platform that analyzes resumes, matches them to job descriptions, and provides personalized interview preparation.

## Features

- 📄 Smart Resume Parsing
- 🎯 AI-Powered Job Matching (60-85% accuracy)
- 💡 Prioritized Improvement Suggestions
- 🎤 Personalized Interview Questions
- ✨ Futuristic Glassmorphism UI

## How to Use

1. Click on **ANALYZE** tab
2. Upload your resume (PDF format)
3. Paste the job description
4. Click **ANALYZE WITH AI**
5. View your match score and suggestions!

## Technology

- **AI Model**: Sentence Transformers (all-MiniLM-L6-v2)
- **Framework**: Streamlit
- **ML**: Scikit-learn, PyTorch
- **Parsing**: PyMuPDF

## Local Setup

```bash
pip install -r requirements.txt
streamlit run ui/app_futuristic.py
```

## License

MIT License - See LICENSE file for details
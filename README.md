🤖 AI Hallucination Detection System

An end-to-end AI application that detects whether an AI-generated response is factually grounded or hallucinated by combining Natural Language Inference (NLI), Semantic Similarity, and Bias Detection.

---
LINK:
https://hallucination-detector-samridhi.streamlit.app/

# 📌 Problem Statement

Large Language Models (LLMs) such as ChatGPT, Gemini, Claude, and Llama can generate fluent and confident responses. However, these responses are not always factually correct and may contain **hallucinations** (false or fabricated information).

This project aims to detect such hallucinations by comparing an AI-generated answer with trusted source information.

---

# 🚀 Solution

The system analyzes an AI-generated answer using three different AI techniques:

* **Natural Language Inference (NLI)** to detect contradiction with the source.
* **Semantic Similarity (Sentence-BERT)** to measure how closely the answer matches the source.
* **Bias Detection** to identify subjective or exaggerated language.

A Decision Engine combines these signals to generate the final hallucination report.

---

# ✨ Features

* Detect AI hallucinations
* Natural Language Inference using Hugging Face Transformers
* Semantic Similarity using Sentence-BERT
* Bias Detection
* Decision Engine for final prediction
* Confidence Score
* Risk Level (Low / Medium / High)
* Interactive Streamlit Web Application
* Evaluation on the HaluEval Dataset

---

# 🏗️ Project Architecture

```
                 User
                  │
                  ▼
         Streamlit Web App
                  │
                  ▼
             Pipeline Engine
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
  NLI Model   Sentence-BERT   Bias Detector
      │           │           │
      └───────────┼───────────┘
                  ▼
           Decision Engine
                  ▼
          Report Generator
                  ▼
      Hallucination Detection Report
```

---

<img width="1915" height="977" alt="Screenshot 2026-07-08 233515" src="https://github.com/user-attachments/assets/1b5bad5d-4db9-41e5-b8e7-78fca7966b8d" />
<img width="1918" height="961" alt="Screenshot 2026-07-08 233653" src="https://github.com/user-attachments/assets/12ac5680-8d44-4291-a225-bb47d5c5bb2b" />
<img width="1918" height="958" alt="Screenshot 2026-07-08 233639" src="https://github.com/user-attachments/assets/a929e400-3cb8-4cfe-bf62-808c52ede74e" />
<img width="1917" height="982" alt="Screenshot 2026-07-08 233633" src="https://github.com/user-attachments/assets/841043ab-73ea-4f42-971e-73f0ce517fdc" />


# 🛠️ Tech Stack

### Programming Language

* Python

### AI / Machine Learning

* Hugging Face Transformers
* BART-Large-MNLI
* Sentence Transformers
* Sentence-BERT
* Scikit-learn
* SpaCy

### Data Processing

* Pandas
* NumPy
* HaluEval Dataset

### Frontend

* Streamlit

---

# 📂 Project Structure

```
AI-Hallucination-Detection-System/

│── app.py
│── requirements.txt
│── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── load_data.py
│   ├── nli_detector.py
│   ├── similarity_module.py
│   ├── bias_detector.py
│   ├── decision_engine.py
│   ├── report_generator.py
│   ├── pipeline.py
│   └── evaluation.py
│
└── tests/
```

---

# 📊 Model Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 67.00% |
| Precision | 68.89% |
| Recall    | 62.00% |
| F1 Score  | 65.26% |

---

# ▶️ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```
---

# 🔮 Future Improvements

* Support multiple LLMs
* Explainable AI (XAI)
* Knowledge Graph based verification
* Real-time API integration
* Batch document verification
* Advanced visualization dashboard

---

# 👩‍💻 Author

**Samridhi Sharma**

B.Tech Computer Science Engineering (AI & ML)

Artificial Intelligence | Machine Learning | NLP | Python

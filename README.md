# 🛡️ Digital Arrest & Scam Detection AI

> *"Not a chatbot — the protective layer that stops the transfer before the NCRP complaint is even needed."*

ET AI Hackathon 2026 | **Problem Statement 6: Digital Public Safety**

🔗 **[View Live Streamlit Application](https://ambqbgw7khqqd93ssyqjdq.streamlit.app)**

---

## 🚀 Overview

**Digital Arrest & Scam Detection AI** is an advanced, proactive communication firewall designed to combat the rising epidemic of cyber scams, extortion calls, and "Digital Arrest" threats. Built for speed and localized safety, it analyzes suspicious text messages, WhatsApp forwards, or call transcripts to instantly spot red flags, generate native advisories, and auto-prepare structured payloads for the National Cybercrime Reporting Portal (NCRP).

---

## ⚙️ System Architecture

The application runs on a robust 4-tier processing architecture ensuring high accuracy, local pattern matching, and state-of-the-art semantic reasoning via Groq.

```text
Input Layer ──> Retrieval & Intelligence ──> Presentation Layer ──> Mitigation & Escalation
```

Here is the detailed structural workflow of the system.
![System Architecture](assets/architecture-diagram.png)

---

## 🌟 Key Interface & Features

### 1. Interactive Detection & Quick Presets
Users can test the system using quick preset examples (such as Digital Arrest (CBI), Bijli Bill Threat, or Custom / FedEx) or paste any custom message. It supports instant multilingual analysis.

### 2. Comprehensive Verdict & Transparency Dashboard
Once a scan runs, the system breaks down the analysis with confidence scores, identified red flags, localized advisory text, and full TF-IDF Retrieval Transparency showing the matched knowledge base patterns and cosine similarity scores.

### 3. Multilingual Support & Instant NCRP Escalation
The application adapts advisory outputs dynamically to native regional languages (such as Hindi, Tamil, and Kannada) and features a direct one-click escalation button to auto-prepare structured incident JSON payloads for reporting to the 1930 NCRP portal.

### 4. Automated Payload Generation
Generates instant downloadable structured JSON files (`NCRP_Report_NCRP-2026-A76E.json`) for effortless handoff to authorities.

---

## 📊 Model Performance & Specs

| Metric | Value |
|---|---|
| Accuracy | `93.3%` |
| Precision | `100.0%` |
| Recall | `90.0%` |
| False Positive Rate | `0.0%` |

*(Evaluated across rigorous test cases)*

**Architecture Specifications:**

* **Retriever:** TF-IDF Cosine Similarity Engine (Local KB Pattern Matcher)
* **Classifier:** Llama-3.3-70B via Groq API (Semantic Reasoning)
* **Languages Supported:** English, Hindi, Tamil, Kannada

---

## 🛠️ Tech Stack

* **Frontend / UI:** Streamlit
* **Intelligence / LLM:** Groq API (Llama-3.3-70B)
* **NLP & Retrieval:** Scikit-Learn (TF-IDF Vectorizer & Cosine Similarity)
* **Data Interchange:** JSON Payload Exporter for NCRP 1930

---

## 💡 Quick Start Locally

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/digital-arrest-detection-ai.git
cd digital-arrest-detection-ai
```

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Set up your environment variables (Groq API Key):**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

**4. Run the Streamlit app:**
```bash
streamlit run app.py
```

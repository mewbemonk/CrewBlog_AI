# 🤖 CrewBlog AI

AI-powered blog generator using multi-agent system with CrewAI 🚀

---

## 📌 Overview

CrewBlog AI is a multi-agent application that automatically generates high-quality blogs using AI.

It uses:
- 🔍 Research Agent → collects latest data from internet  
- ✍️ Writer Agent → converts data into a structured blog  

---

## ⚙️ Tech Stack

- CrewAI (Multi-agent framework)
- LangChain (Tools integration)
- DuckDuckGo Search (Internet access)
- Google Gemini API (LLM)
- Streamlit (Frontend UI)

---

## 🚀 Features

- ✅ Multi-agent architecture  
- 🌐 Real-time internet data fetching  
- ✍️ Auto blog generation (Intro + Body + Conclusion)  
- 🎯 Clean and simple UI  
- ⚡ Fast and lightweight  

---

## 📂 Project Structure


CrewBlogo AI/
│── agents.py
│── tasks.py
│── tools.py
│── crew.py
│── app.py
│── requirements.txt


---

## 🔧 Installation

### 1. Clone repo
```bash
git clone https://github.com/mewbemonk/crewblog-ai.git
cd CrewBlogo AI
2. Create virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt


▶️ Run the App
Streamlit UI
streamlit run app.py
CLI (optional)
python crew.py
🧠 How It Works
User Input (topic)
        ↓
Research Agent (internet search)
        ↓
Writer Agent (blog generation)
        ↓
Final Output (Streamlit UI)
💡 Example

Input:

Future of AI

Output:

3 paragraph blog
Simple and clear explanation
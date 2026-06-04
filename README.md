# 🎯 AI Career Coach

Get a personalized AI career roadmap based on your profile, skills, and goals. Ask follow-up questions with full conversation memory — powered by LLaMA 3.1.

---

## 🎯 What This Does

- **Analyzes your profile** — experience, skills, goals
- **Generates personalized roadmap** — specific to your situation
- **Remembers conversation** — ask follow-up questions naturally
- **Realistic advice** — timeline, salary expectations, projects to build
- **Saves advice to file** — keep your roadmap for reference

---

## 💬 Example Output

```
🎯 AI CAREER COACH — Powered by LLaMA 3.1

Your name: Vasavi
Years of experience: 7
Current role: Frontend Developer
Current skills: React, JavaScript, HTML, CSS
Target AI role: AI Engineer
Timeline: 2 months
Location: India

⏳ Analyzing your profile...

1. PROFILE ASSESSMENT
Strong foundation! 7 years React experience is valuable.
Your CS degree and API integration experience
are directly transferable to AI engineering.

2. ARE YOU ON THE RIGHT TRACK?
Yes! Your timeline is ambitious but achievable.

3. TOP 3 SKILLS TO FOCUS ON
- LangChain + RAG pipelines
- Python for AI (not full stack — just AI patterns)
- Prompt Engineering

4. PROJECTS TO BUILD
- Document chatbot using RAG
- AI-powered React dashboard
- API wrapper for LLM integration

5. REALISTIC TIMELINE
Week 1-2: Python + LLM APIs
Week 3-4: LangChain + RAG
Week 5-6: Projects + GitHub
Week 7-8: Apply + Interview prep

6. SALARY EXPECTATION (India)
AI Frontend Engineer: ₹15-25 LPA
AI Engineer: ₹20-35 LPA

7. MOTIVATIONAL MESSAGE
Your React background is your superpower!
Most AI engineers can't build UIs. You can do both.

---

You: What should I learn first?
🤖 Coach: Start with Python basics — just enough for AI...
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core language |
| **Groq API** | Fast LLM inference |
| **LLaMA 3.1** | AI model for advice |
| **Prompt Engineering** | Structured career roadmap output |
| **Conversation Memory** | Context retention across questions |
| **python-dotenv** | Secure API key management |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/vasavivas/ai-career-coach
cd ai-career-coach
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup API key
```bash
cp .env.example .env
# Add your free Groq API key from console.groq.com
```

### 4. Run the app
```bash
python app.py
```

---

## 🔑 Key Concepts Used

**Prompt Engineering**
Structured system prompt with exact sections forces AI to give organized, actionable advice every time.

**Conversation Memory**
Full conversation history sent with every message — AI remembers everything discussed.

**Dynamic Prompts**
User profile injected into prompt at runtime — every user gets completely personalized advice.

**Temperature Control**
Set to 0.3 — slightly creative for personalized advice but still factual and grounded.

---

## 👩‍💻 Author

**Vasavi Parla** — AI Engineer | React Developer
- LinkedIn: [vasavi-parla](https://www.linkedin.com/in/vasavi-parla-059a6aa0)

---

## 📄 License
MIT License

# 🤖 AI Resume Screening System
### Powered by Groq + LangChain + LangSmith

> **Assignment:** GenAI – AI Resume Screening System with Tracing  
> **Pipeline:** `Resume → Extract → Match → Score → Explain → Trace`

---

## 📁 Project Structure

```
ai_resume_screener/
│
├── main.py                    ← Entry point (run this!)
├── notebook.ipynb             ← Jupyter Notebook version
├── requirements.txt           ← All dependencies
├── .env.example               ← API key template (copy → .env)
├── screening_report.txt       ← Auto-generated after run
│
├── prompts/
│   ├── __init__.py
│   └── templates.py           ← All 4 LangChain PromptTemplates
│
├── chains/
│   ├── __init__.py
│   └── pipeline.py            ← LCEL pipeline + @traceable
│
├── utils/
│   ├── __init__.py
│   └── reporter.py            ← Report formatting & saving
│
└── samples/
    ├── __init__.py
    └── data.py                ← 3 resumes + job description
```

---

## ⚡ Quick Start (VS Code / CMD Prompt)

### 1. Get API Keys (FREE)

| Service | URL | Purpose |
|---------|-----|---------|
| **Groq** | https://console.groq.com/keys | LLM (free, fast) |
| **LangSmith** | https://smith.langchain.com/ | Tracing (free tier) |

---

### 2. Setup (CMD / Terminal)

```bash
# Step 1: Clone or extract the project
cd ai_resume_screener

# Step 2: Create virtual environment
python -m venv venv

# Step 3: Activate virtual environment
# Windows CMD:
venv\Scripts\activate

# Windows PowerShell:
venv\Scripts\Activate.ps1

# Mac/Linux:
source venv/bin/activate

# Step 4: Install dependencies
pip install -r requirements.txt

# Step 5: Setup your API keys
copy .env.example .env        # Windows
# OR
cp .env.example .env          # Mac/Linux

# Step 6: Edit .env with your real API keys
# Open .env in VS Code or Notepad and fill in:
#   GROQ_API_KEY=gsk_xxxxxxxxxxxx
#   LANGCHAIN_API_KEY=lsv2_xxxxxxxxxxxx
```

---

### 3. Run the System

```bash
# Option A: Run Python script
python main.py

# Option B: Run Jupyter Notebook
jupyter notebook notebook.ipynb
```

---

## 🔑 Setting Up Your .env File

```env
# .env  (DO NOT commit this to GitHub)

GROQ_API_KEY=gsk_your_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2_your_key_here
LANGCHAIN_PROJECT=ai-resume-screener
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
```

---

## 🏗️ Pipeline Architecture

```
┌─────────────┐
│   Resume    │  (Strong / Average / Weak)
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  Step 1: EXTRACT    │  → Skills, Experience, Tools
│  (PromptTemplate)   │
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  Step 2: MATCH      │  → Compare vs Job Description
│  (PromptTemplate)   │
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  Step 3: SCORE      │  → 0-100 with breakdown
│  (PromptTemplate)   │    (Few-shot examples used)
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  Step 4: EXPLAIN    │  → Recommendation + reasoning
│  (PromptTemplate)   │
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  LangSmith Trace    │  → Dashboard monitoring
└─────────────────────┘
```

---

## 📊 LangSmith Tracing

After running, open: **https://smith.langchain.com/**

You will see:
- ✅ 3 runs (one per candidate: Strong, Average, Weak)
- ✅ All 4 pipeline steps visible per run
- ✅ Input/output for each chain step
- ✅ Latency and token usage

**Screenshot these for your submission!**

---

## 🧪 Test Candidates

| Candidate | Type | Expected Score |
|-----------|------|---------------|
| Priya Sharma | Strong | 85-95 / 100 |
| Rahul Mehta | Average | 45-65 / 100 |
| Amit Verma | Weak | 10-25 / 100 |

---

## 🛠️ Technologies Used

- **Groq** – Fast, free LLM inference (llama-3.1-8b-instant)
- **LangChain** – Pipeline framework (LCEL, PromptTemplate)
- **LangSmith** – Tracing, debugging, monitoring
- **Python-dotenv** – Environment variable management
- **Pydantic** – Data validation

---

## 💡 Prompt Engineering Features

- ✅ Clear instructions with strict output format
- ✅ Anti-hallucination rules ("ONLY extract what is in the resume")
- ✅ Few-shot examples in scoring prompt
- ✅ Structured output with section headers
- ✅ LangSmith tags for run organization

---

## ❓ Troubleshooting

| Problem | Fix |
|---------|-----|
| `GROQ_API_KEY not set` | Copy `.env.example` → `.env` and add key |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `venv not activated` | Run `venv\Scripts\activate` (Windows) |
| LangSmith not showing traces | Check `LANGCHAIN_TRACING_V2=true` in .env |
| Rate limit error | Wait 30 seconds and re-run |

---

## 📝 Output Files

After running, you'll get:
- `screening_report.txt` – Full text report of all 3 candidates
- LangSmith dashboard – Visual traces of all pipeline runs

---

*Built for GenAI Assignment | LangChain + Groq + LangSmith*

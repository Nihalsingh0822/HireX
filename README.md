
# 🚀 HireX (AI-Powered Job Application Agent)

An intelligent automation system that extracts job listings directly from company websites , analyzes them using AI, and streamlines the job application workflow — reducing manual effort and improving efficiency.

---

## 🧩 Problem

Applying to jobs today is not just repetitive — it's also unreliable and risky.

Most candidates:

- ⏱️ Spend hours searching across platforms like LinkedIn and Naukri
- 📄 Manually read repetitive job descriptions
- ❌ Apply without knowing actual relevance
- ✍️ Struggle to personalize applications

⚠️ Major Issue: Fake & Low-Quality Listings

### Many job platforms are flooded with:

- Sales-driven companies posing as tech/job roles
- Listings that collect user data without real hiring intent
-  Recruiters promoting paid courses or training programs instead of jobs

### This leads to:

- Wasted time
- Data misuse risks
- Poor job search experience
## 💡 Solution

This system takes a trust-first, automation-driven approach.

Instead of relying on third-party job platforms, it:

- ✅ Directly scrapes job listings from official company websites
- 🧠 Uses AI to analyze and validate job relevance
- 🎯 Filters out low-quality or misleading listings
- ⚡ Automates the job discovery and application process
- 🚀 Key Advantage

🛡️ No middlemen. No fake listings. Only verified opportunities.

Eliminates platform noise,
Reduces exposure to scams,
Ensures higher-quality, authentic job listings,
🔥 Why This Matters

Unlike traditional job automation tools, this system focuses on:

Trust (authentic job sources)
Efficiency (automation)
Intelligence (AI filtering + matching)

---

## 🎯 Approach

Instead of:

```
Search → Read → Apply → Repeat ❌
```

This system performs:

```
Extract → Analyze → Match → Generate → Assist → Optimize ✅
```

---

### ⚙️ Core Pipeline

```
Job Sources → Scraper → Regex Cleaner → AI Extractor → Embedding Engine → Semantic Matcher → Response Generator → Output
```

---

# 🔁 Iterations

## v1 — Basic Scraper (Static + Dynamic Handling)
- Extracted job listings using BeautifulSoup  
- Integrated Selenium to handle dynamic websites  
- Supported:
  - Static page scraping  
  - JavaScript rendering  
  - Scrolling and interaction  
  - Basic login flows  

**Problem:**  
Collected data was highly unstructured and noisy  

---

## v2 — Structured Parsing
- Extracted key fields:
  - Skills  
  - Role requirements  
  - Experience  
- Stored structured data in JSON format  

**Problem:**  
No filtering or prioritization → resulted in low-quality outputs  

---

## v3 — Multi-Platform Scraping (ATS-Specific)
- Built dedicated scrapers for:
  - Greenhouse  
  - Lever  
  - Workday  
- Enabled direct extraction from company ATS systems  

**Problem:**  
Raw data was extremely noisy:
- HTML clutter  
- Repeated text  
- Irrelevant sections  

---

## v4 — Regex-Based Data Cleaning
- Implemented preprocessing layer using regex to:
  - Remove HTML artifacts and symbols  
  - Eliminate duplicate/redundant text  
  - Filter irrelevant sections (legal text, navigation, etc.)  
- Produced cleaner job descriptions  

**Problem:**  
Data was clean but lacked semantic understanding  

---

## v5 — AI-Based Extraction & Summarization
- Applied LLMs on cleaned descriptions to:
  - Summarize job roles  
  - Extract structured fields:
    - Experience  
    - Salary (if available)  
    - Employment type  
    - Requirements  
- Converted raw text → meaningful structured insights  

**Problem:**  
Still lacked intelligent filtering of the *best* opportunities  

---

## v6 — Smart Matching Engine
- Implemented hybrid matching:
  - Semantic similarity (embeddings)  
  - Keyword-based relevance  
  - User preferences  
- Ranked jobs using a relevance score  

**Result:**  
Delivered personalized and prioritized job recommendations  

---

## v7 — Automation + Response Generation
- Generated:
  - Personalized cover letters  
  - Application responses  
- Reduced manual effort and improved application quality  

---
---
## 🏗️ Architecture
---
```
User Query (Skills / Role / Preferences)
        │
        ▼
┌────────────────────────────┐
│ Query Understanding Layer  │
│ (AI parses intent)         │
│ - role                     │
│ - requirements             │
│ - job type                 │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Query Embedding Generator  │
│ (convert query → vector)   │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Hybrid Retrieval Engine    │
│ - Semantic Search          │
│ - Keyword Match            │
│ - Filter (type/location)   │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Relevance Filtering        │
│ (threshold / basic scoring)│
└─────────┬──────────────────┘
          │ Relevant
          ▼
┌────────────────────────────┐
│ Ranking Engine             │
│ - Match %                  │
│ - Recency                  │
│ - Keyword boost            │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Response Generator         │
│ (optional AI summary)      │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Confidence Score           │
│ (based on similarity)      │
└─────────┬──────────────────┘
          │
          ▼
┌────────────────────────────┐
│ Final Output               │
│ Jobs + Match % + Summary   │
└────────────────────────────┘
```
---
## 📁 Project Structure
---

```
job-searching/
|-- ai/
|   |-- process_ai.py
|   `-- prompt.py
|-- backend/
|   |-- app.py
|   |-- config.py
|   |-- database.py
|   |-- models.py
|   `-- routes.py
|-- docs/
|-- frontend/
|   |-- index.html
|   |-- index.css
|   |-- style.css
|-- README/
|   `-- README.md
|-- scrappers/
|   |-- __init__.py
|   |-- base_scrapper.py
|   |-- greenhouse_scrapper.py
|   |-- lever_scrapper.py
|   |-- static_scrapper.py
|   `-- workday_scrapper.py
|-- services/
|   `-- scrapper_services.py
|-- worker/
|   |-- utils/
|   |-- db_utils.py
|   |-- html_cleaner.py
|   |-- job_processor.py
|   |-- regex_cleaner.py
|   `-- worker.py
|-- .env
|-- .env.example
|-- test_cleaner.py
```
---


## 🚀  PROJECT SETUP GUIDE

---

### 🧱 1. Clone & Setup

```bash
git clone https://github.com/your-username/job-automation-ai
cd job-automation-ai

python -m venv .venv
```

### Activate environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

---

## 📦 2. Install Dependencies

`requirements.txt` file:

```txt
flask
sqlalchemy
psycopg2-binary
beautifulsoup4
requests
numpy
python-dotenv
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 3. Configure API Keys

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_openrouter_key_here
```

👉 Get your API key from: [https://openrouter.ai](https://openrouter.ai)

---


## 📊 Standard potrals Vs HireX
| Feature          | Ordinary Job Portal | HireX                         |
| ---------------- | ------------------- | ----------------------------   |
| 🔍 Search        | Keyword-based       | **Semantic + AI-based**       |
| 🧠 Understanding | None                | **Understands user intent**   |
| 📄 Job Data      | Raw descriptions    | **Structured (AI extracted)** |
| 🎯 Matching      | Basic filters       | **Match % + ranking**         |
| ⚡ Intelligence  | Static              | **Dynamic + AI-powered**      |
| 🧾 Output        | List of jobs        | **Ranked, relevant results**  |
| 🔄 Learning      | No                  | Can be improved anytime       |


## 🚀 Future Enhancements

* One-click auto apply
* Resume optimization using AI
* Chrome extension
* Application tracking dashboard
* SaaS deployment

---

## 💡 Why This Project Matters

This project demonstrates:

* Real-world problem solving
* AI + automation integration
* System design thinking
* Product-oriented development

**Not just a project — a scalable product idea.**

---

## Author

** Nihal Singh**
- B.Tech CSE (AI/ML) | Backend developer | Startup Enthusiast
- Email - nihalsingh2208@gmail.com
- [LinkedIn](https://www.linkedin.com/in/nihal-singh-b29687237/)

---

## ⭐ Support

If you found this useful, give it a ⭐ and connect!




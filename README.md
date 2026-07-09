# Lead Qualification Agent

An AI-powered lead qualification assistant built with **LangGraph**, **LangChain**, **Groq**, and **Pydantic**. This project evaluates sales leads, generates scores, and classifies them into deterministic tiers for fast, repeatable sales prioritization.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-success)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

Sales teams often receive high volumes of inbound leads and need a consistent evaluation process. The Lead Qualification Agent automates this process using a structured workflow:

- Validate incoming lead data
- Evaluate leads with a Groq-powered LLM
- Parse and validate structured JSON output
- Apply deterministic business rules for Hot/Warm/Cold tiers
- Export results to JSON and CSV
- Print a summary report

This makes lead triage faster, more consistent, and easier to integrate with existing workflows.

---

## Features

- 🤖 AI-powered lead evaluation using Groq
- 🔄 LangGraph workflow orchestration
- ✅ Input validation with Pydantic
- 📊 Structured LLM output validation
- 🔥 Deterministic Hot/Warm/Cold tiering
- 📁 Batch processing from `sample_leads.json`
- 📄 JSON and CSV exports
- ⚠️ Graceful error handling and reporting

---

## Architecture

```text
sample_leads.json
      │
      ▼
   Load Leads
      │
      ▼
 Validate Input
      │
      ▼
LangGraph Workflow
      │
      ▼
 Evaluate with Groq
      │
      ▼
   Parse JSON Output
      │
      ▼
 Validate Response
      │
      ▼
 Compute Lead Tier
      │
      ▼
 Export JSON / CSV
      │
      ▼
  Console Summary
```

---

## Workflow

The app executes a linear LangGraph workflow:

1. Load lead records from `sample_leads.json`
2. Validate required fields and business rules
3. Send the lead to Groq using a structured prompt
4. Extract and parse JSON from the model output
5. Validate the LLM response with Pydantic
6. Derive a deterministic lead tier from the score
7. Export results and print a summary

---

## Project Structure

```text
lead-qualification-agent/
├── app.py
├── graph.py
├── nodes.py
├── state.py
├── models.py
├── llm.py
├── prompts.py
├── utils.py
├── sample_leads.json
├── outputs/
│   ├── output.json
│   └── output.csv
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Installation

```bash
git clone https://github.com/yourusername/lead-qualification-agent.git
cd lead-qualification-agent
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add:

```ini
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
OUTPUT_DIR=outputs
```

---

## Run the Project

```bash
python app.py
```

---

## Sample Input

```json
{
  "name": "John Smith",
  "company": "ABC Pvt Ltd",
  "role": "CTO",
  "company_size": 250,
  "budget": "High",
  "interest": "Looking for AI automation",
  "notes": "Requested demo"
}
```

---

## Sample Output

```json
{
  "name": "John Smith",
  "company": "ABC Pvt Ltd",
  "score": 90,
  "tier": "Hot",
  "confidence": 0.90,
  "reason": "Strong company fit, high budget, and clear buying intent.",
  "next_action": "Schedule demo within 24 hours."
}
```

---

## Console Summary

```text
Loaded 3 leads

Processing Lead 1...
Score : 90
Tier  : Hot

Processing Lead 2...
Score : 80
Tier  : Warm

Processing Lead 3...
Score : 40
Tier  : Cold

=========================
Processing Complete
=========================
Total Leads : 3
Hot : 1
Warm : 1
Cold : 1
Average Score : 70.0

Results saved to:
outputs/output.json
outputs/output.csv
```

---

## Design Decisions

- Used **LangGraph** to create a modular and maintainable workflow.
- Used **Groq** for structured LLM evaluation.
- Used **Pydantic** for input and output validation.
- Kept lead tiering deterministic to ensure consistent business logic.
- Exported results to both JSON and CSV for easy review.

---

## Trade-offs

- Prioritizes clarity and reproducibility over production deployment.
- Processes static sample leads rather than integrating a live CRM.
- Uses prompt-driven LLM evaluation instead of a trained lead scoring model.

---

## Future Improvements

- CRM integration (Salesforce / HubSpot)
- Lead enrichment via external APIs
- Auto-generated email follow-ups
- React dashboard or FastAPI backend
- Multi-agent sales workflows
- Historical analytics and reporting
- Human review queue for low-confidence leads

---

## License

MIT

---

## Author

**Ejaz M B**

AI & Machine Learning Engineer


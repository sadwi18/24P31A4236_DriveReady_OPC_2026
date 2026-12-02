# Multi-Vendor BOQ Assistant: Drive Ready AI Agents (OPC)
 
**Korada Satya Sadwika** (24P31A4236)
**Department of Technical Training, Aditya University**
 
This repository records my work on a bilingual (**English and Telugu**) **Multi-Vendor Photo-to-Estimate and Bill of Quantities (BOQ) Assistant** for cement, steel and glass suppliers in BNI business networks. It progresses from LLM basics and prompting to tool calling, retrieval and LangGraph routing.
 
---
 
## Use Case
 
The assistant handles building material enquiries and preliminary BOQ estimates without guessing prices, stock or delivery commitments.
 
- **Materials:** cement (such as OPC 53), steel (such as Fe-550D TMT bars) and glass (such as toughened glass), with units (`bag`, `kg`, `sqft`), rates in INR, stock and supplier details.
- **Languages:** English and Telugu (`తెలుగు`).
- **Approval:** answers come from catalogue and policy records. Firm quotes, inventory updates and vendor orders require the owner's confirmation (`yes`).
## Repository Map
 
```text
24P31A4236_DriveReady_OPC_2026/
├── Day_1/   # Temperature, grounding, memory and token usage
├── Day_2/   # Prompt rules, few-shot classification, JSON parsing, MAX_TURNS
├── Day_3/   # LangChain assistant, CSV evaluation, prompt tuning
├── Day_4/   # Tools, Pydantic validation, Google Sheets logging
├── Day_5/   # ChromaDB retrieval and conversation memory
├── Day_6/   # LangGraph intent routing and streamed tests
└── README.md
```
 
## Progress Log
 
| Day | Topic | Work done |
|---|---|---|
| 1 | LLM basics and prompting | Compared temperatures 0.2 and 1.2, tested grounding rules, stateless and history-based calls, and English and Telugu token usage. Wrote the first BOQ prompt. |
| 2 | Experiments and parsing | Compared prompts with and without rules, built a few-shot classifier, parsed JSON with `try/except`, studied `MAX_TURNS` and added catalogue lookup and calculation helpers. |
| 3 | Assistant and evaluation | Built a LangChain assistant, ran CSV test cases and tuned the prompt based on failures. |
| 4 | Tool calling | Added typed tools, validated inputs with Pydantic and logged draft entries to Google Sheets using `gspread`. |
| 5 | Retrieval and memory | Stored catalogue and policy records in ChromaDB and handled follow-up questions. |
| 6 | Intent routing | Built a `StateGraph` with `estimate`, `catalog_faq` and `other` branches, drew the graph, tested each path and prepared for owner approval on Day 7. |
 
## Tech Stack
 
Python, LangChain, LangGraph, ChromaDB, Pydantic, Pandas, `gspread`, Groq API and Google Colab. VS Code and GitHub are used from the Day 7 lab.
 
## Security
 
API keys and credentials are stored in Google Colab Secrets. None are written in the code.
 

# Day 7: VS Code Setup, Role Hand-Offs & Owner Approval — Multi-Vendor BOQ Assistant

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**

---

## Overview

Day 7 transitions the **Multi-Vendor BOQ Assistant** (for construction material estimation and sourcing across **cement**, **steel**, and **glass** suppliers) from exploratory notebook cells into a structured, multi-file Python project in **VS Code**. It sets up isolated dependencies, environment-based secrets, and Git ignore rules before splitting estimation intake from record persistence.

The workflow separates **Sales & Estimation Support** from **Operations**, passing a validated BOQ line-item hand-off through a shared LangGraph state. Between drafting an estimate and recording it, a human-in-the-loop gate pauses execution via checkpoints, `interrupt()`, and `Command(resume=...)` so nothing is committed to the BOQ log without the owner's sign-off[cite: 1, 2].

---

## Tasks & Implementations

### 1. Moving from Google Colab to VS Code
- **Concept:** Structuring an agent workflow as a maintainable local Python codebase rather than a single notebook.
- **Implementation:**
  - Organize the workspace into modular files (`app.py`, `graph.py`, `tools.py`) along with `requirements.txt`, `.env`, and `.gitignore`.
  - Open the project directory in VS Code and run execution commands from the integrated terminal.
- **Expected Learning:**
  - Multi-file layout separates entry points, graph orchestration, and domain helpers for easier maintenance.
  - `app.py` serves as the interactive CLI runner for client BOQ requests and owner decisions.

### 2. Virtual Environment, Dependencies & Secrets
- **Concept:** Isolating runtime packages per project and keeping API credentials and local artifacts out of version control.
- **Implementation:**
  - Provision a local environment with `python -m venv .venv`, activate it in the terminal, and install dependencies from `requirements.txt`.
  - Store `GROQ_API_KEY` inside `.env` and load it at runtime via `load_dotenv()`.
  - Exclude `.env`, `.venv/`, `__pycache__/`, `data/`, and credentials files in `.gitignore` prior to committing.
- **Expected Learning:**
  - `.venv` prevents dependency conflicts across projects while `requirements.txt` documents required packages.
  - `.env` keeps sensitive keys out of source files, and `.gitignore` blocks accidental uploads to GitHub.

### 3. Splitting One Agent into Two Roles
- **Concept:** Separating client-facing BOQ intake and rate guidance from post-approval record logging.
- **Implementation:**
  - Assign **Sales & Estimation Support** to interpret client requests, collect BOQ details, and calculate draft totals.
  - Assign **Operations** to record approved BOQ line items and return confirmation summaries.
  - Keep responsibilities distinct so estimation parsing and persistence can be tested independently.
- **Expected Learning:**
  - Focused roles reduce prompt overload and make behavior easier to verify.
  - Splitting intake from logging establishes a clear control boundary before writing business records.

### 4. Hand-Off Through Shared State
- **Concept:** Passing structured, schema-checked data between workflow steps using a shared state object.
- **Implementation:**
  - Define a `BOQState` (`TypedDict`) carrying fields such as `message`, `boq`, `approved`, and `reply`.
  - Validate client inputs against a Pydantic `BOQItem` schema (`client`, `vendor`, `material`, `qty`, `site_date`) and attach unit/total calculations in the intake step.
  - Read `state["boq"]` during owner review and again in `operations` when logging approved items.
- **Expected Learning:**
  - Shared state acts as the single source of truth across nodes in the graph.
  - Strict Pydantic validation ensures downstream steps receive clean, predictable fields rather than raw text.

### 5. Checkpoints – Save, Pause & Resume
- **Concept:** Persisting step-by-step graph state under a `thread_id` so execution can pause and resume cleanly.
- **Implementation:**
  - Compile the graph with `InMemorySaver()` as the checkpointer.
  - Pass a `thread_id` in `config={"configurable": {"thread_id": ...}}` for each workflow run.
  - Reuse the same `config` when resuming a paused run so prior node outputs are preserved.
- **Expected Learning:**
  - Checkpointers snapshot state after transitions, enabling pause-and-resume workflows.
  - Matching `thread_id` links a resume call to the exact interrupted run; `InMemorySaver()` fits local lab runs, while durable storage suits production.

### 6. Human-in-the-Loop (HITL) Approval
- **Concept:** Placing explicit owner sign-off between draft preparation and commitment of business records.
- **Implementation:**
  - Surface a concise summary of the proposed BOQ item (`client`, `vendor`, `material`, `qty`, `unit`, `site_date`, `total`) for owner review.
  - Prompt for a clear `yes`/`no` decision before any CSV write occurs.
  - Block unapproved or schema-invalid requests from reaching `operations`.
- **Expected Learning:**
  - Automation can draft estimates quickly while humans retain final authority over commitments.
  - Enforcing approval in the graph topology is stronger than relying solely on prompt instructions.

### 7. `interrupt()` & `Command(resume=...)`
- **Concept:** Pausing inside a graph node to collect external input and resuming execution with that response.
- **Implementation:**
  - Call `interrupt(...)` inside `owner_approval` with the approval prompt and draft `boq` payload.
  - Check for `"__interrupt__"` in `graph.invoke(...)` output inside `app.py`, collect the owner's `yes`/`no` response, and resume with `Command(resume=answer)` using the same `config`.
  - Keep side effects such as CSV writing out of the pre-interrupt section of `owner_approval`.
- **Expected Learning:**
  - `interrupt()` halts execution and returns control to the caller with the interrupt payload.
  - `Command(resume=...)` supplies the answer back to `interrupt()`, and because nodes re-run from the top on resume, saving belongs in a downstream node.

### 8. Building the Approval Graph – Sales → Owner → Operations
- **Concept:** Wiring conditional routing so persistence only occurs after explicit owner approval.
- **Implementation:**
  - Build a graph with `sales`, `owner_approval`, `operations`, and `decline` nodes connected from `START` to `sales` to `owner_approval`.
  - Route `"yes"`/`"y"` decisions to `operations` (appending to `data/boq_items.csv`) and `"no"` decisions to `decline` (returning a polite non-confirmation reply without modifying the CSV).
  - Test approved, declined, and invalid/incomplete BOQ inputs to verify all paths.
- **Expected Learning:**
  - Graph edges guarantee that `operations` runs only after approval.
  - Rejected requests leave `data/boq_items.csv` untouched, and invalid inputs fail cleanly prior to approval.

---

## Technology Stack

- **Language & IDE:** Python, VS Code (integrated terminal)
- **LLM & Agent Stack:** LangChain, `ChatGroq`, Groq API
- **Workflow & State:** LangGraph, `TypedDict`, `InMemorySaver`, `interrupt()`, `Command(resume=...)`
- **Validation & Config:** Pydantic, `python-dotenv`, `.env`
- **Storage & Version Control:** Local CSV (`data/boq_items.csv`), Git, `.gitignore`

---

## Learning Outcomes

By completing Day 7 for the Multi-Vendor BOQ Assistant, we will be able to:

1. Structure an AI workflow into clean local Python modules in VS Code.
2. Create and activate a Python `.venv` environment for project isolation.
3. Manage dependencies via `requirements.txt` and protect API keys with `.env` and `.gitignore`.
4. Separate estimation intake (`sales`) from record persistence (`operations`).
5. Pass structured, Pydantic-validated BOQ data through shared graph state.
6. Use `InMemorySaver()` and `thread_id` checkpoints to pause and resume graph runs.
7. Design effective Human-in-the-Loop approval checkpoints for business actions.
8. Pause execution with `interrupt()` and resume safely with `Command(resume=...)`.
9. Enforce approval-before-save routing in LangGraph and test both approved and declined flows.

---

## Final Outcome

A VS Code-based **Multi-Vendor BOQ Assistant** workflow in which `sales` extracts a validated BOQ line item and calculates its total, `owner_approval` pauses execution for an explicit `yes`/`no` decision via `interrupt()` and `Command(resume=...)`, and `operations` appends the item to `data/boq_items.csv` only when approved.

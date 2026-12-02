# Day 6: Intent Routing with LangGraph
 
**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**
 
## About
 
Day 6 uses **LangGraph** to send each message to the right branch based on its intent. It is applied to a BOQ assistant for cement, steel and glass suppliers in BNI networks, in English and Telugu. There is no checkpointer yet, so each message is handled on its own.
 
## Tasks
 
### 1. State and intent classifier
 
A `TypedDict` holds the message, intent and response. A Pydantic model with `Literal` options, used with `.with_structured_output(...)`, limits the classifier to valid route names.
 
### 2. Graph and conditional edges
 
A `StateGraph` is built with at least three nodes and a conditional edge after the classifier. Each branch has its own tools and a short system prompt, then connects to `END`.
 
### 3. Checking the graph
 
The compiled graph is drawn with `get_graph().draw_mermaid_png()` and compared with a paper sketch, where decisions are shown as diamonds. Every branch is run using `graph.stream(..., stream_mode="updates")`, and the output is saved in the notebook.
 
## BOQ Assistant
 
| Intent | Handles |
|---|---|
| `estimate` | BOQ and cost estimates, using rate lookup and draft line tools |
| `catalog_faq` | Rates, stock, units, delivery, billing and language policy |
| `other` | Greetings and unrelated messages |
 
Replies follow the customer's language, English or Telugu (`తెలుగు`). Estimates remain drafts. Firm quotes, stock updates and vendor orders will need the owner's `yes`, an approval step planned for Day 7.
 
### Test cases
 
1. A rate and delivery or policy question, routed to `catalog_faq`.
2. An estimate request with buyer name, materials and quantities, routed to `estimate`.
3. A Telugu pricing or catalogue question, routed correctly and answered in Telugu.
4. A greeting or unrelated message, routed to `other`.
## Preparation for Day 7
 
- Set up Python and VS Code, and check access to the repository `24P31A4246_DriveReady_OPC_2026`.
- List every action that needs the owner's approval, such as finalising quotes, updating stock and placing or notifying vendor orders.
## Tools Used
 
- Python on Google Colab
- LangGraph
- LangChain (`create_agent`, `@tool`) and Pydantic
- Pandas and supplier catalogue records
- Google Colab Secrets for API keys
## What This Day Covers
 
- Defining graph state and intent labels
- Routing messages through conditional edges
- Visualising the graph and tracing each path
- Preparing for owner approval on Day 7
 

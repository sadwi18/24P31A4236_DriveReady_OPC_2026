# Day 4: Tool-Calling Agents, Pydantic Validation and Order Logging
 
**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**
 
## About
 
Until Day 3, the assistant only replied with text. On Day 4 it can call Python functions, check the inputs with **Pydantic** and record entries in **Google Sheets**. The pattern is applied to a BOQ assistant for cement, steel and glass suppliers in BNI networks, in English and Telugu.
 
## Tasks
 
### 1. Custom tools
 
Python functions are written with clear names, type hints and docstrings, then bound to the model. The model decides whether to call a tool or reply directly. The arguments passed and values returned are traced to check that the final reply matches what actually happened.
 
### 2. Input validation
 
Pydantic `BaseModel` schemas define the required fields, such as buyer name, material, quantity, unit and notes. Zero or negative quantities and missing values are rejected. If a detail is missing, the assistant asks for it instead of filling in a placeholder.
 
### 3. Logging to Google Sheets
 
Validated entries are added as rows using `gspread`. After test prompts, the sheet is checked to confirm that each value is in the correct column.
 
## BOQ Assistant
 
- **Tools:** look up material rates and calculate preliminary line and total amounts.
- **Fields:** buyer name, material, quantity, unit, rate or estimate, and optional site or delivery notes in English or Telugu (`తెలుగు`).
- **Logging:** each entry is saved as a draft, pending the owner's approval.
- **Limits:** logging a draft does not dispatch an order or reserve stock. Both need the owner's sign-off.
### Test cases
 
1. A complete request with buyer name, material and quantity.
2. A request missing the quantity or buyer name.
3. A rate lookup or request covering several materials.
4. A request in Telugu.
5. An invalid, zero or negative quantity.
## Tools Used
 
- Python on Google Colab
- LangChain tools, Pydantic and the Groq API
- `gspread`, Google Sheets and Pandas
- Google Colab Secrets and service account authentication
## What This Day Covers
 
- Writing tools the model can call
- Validating inputs before acting on them
- Recording entries in a spreadsheet
- Keeping estimates as drafts until the owner confirms them
 

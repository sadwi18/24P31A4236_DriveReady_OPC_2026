# Day 5: Retrieval with ChromaDB and Conversation Memory
 
**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**
 
## About
 
Day 5 adds two things to the assistant: it can search for relevant information in **ChromaDB**, and it can remember earlier turns. This removes the need to put every fact in the prompt. Both are applied to a BOQ assistant for cement, steel and glass suppliers in BNI networks, in English and Telugu.
 
## Tasks
 
### 1. Storing knowledge in ChromaDB
 
Policies, product details and supplier notes are split into small records and added to a ChromaDB collection with metadata. Sample questions are used to check that the right records come back.
 
### 2. Answering from retrieved records
 
The ChromaDB search is wrapped as a retrieval step or tool. The model answers from what is retrieved and says so when nothing relevant is found. It is tested with questions both inside and outside the stored knowledge, since a weak match should not be treated as fact.
 
### 3. Conversation memory
 
Earlier messages are passed along, so a follow-up about price or quantity can refer to an item already mentioned. Replies with and without memory are compared. Memory helps with context, but exact figures and policies still come from retrieval.
 
## BOQ Assistant
 
- **Knowledge base:** item details, units, supplier notes, delivery and billing terms, and rules for both languages.
- **Follow-ups:** the assistant keeps track of the material or estimate being discussed, in English or Telugu (`తెలుగు`).
- **Limits:** it does not make up prices, stock or delivery timelines. Firm quotes, stock deductions and vendor orders need the owner's approval.
### Test cases
 
1. A policy or material specification question answered through retrieval.
2. A follow-up that refers to an earlier item without naming it again.
3. A catalogue or policy question in Telugu.
4. A question with no matching information in ChromaDB.
5. A BOQ requirement refined over two or three messages.
## Tools Used
 
- Python on Google Colab
- ChromaDB for storage and search
- LangChain with the Groq API
- Pandas for knowledge records
- Google Colab Secrets for API keys
## What This Day Covers
 
- Adding knowledge to ChromaDB and searching it by meaning
- Answering from retrieved records, with a clear fallback
- Handling follow-up questions using memory
- Applying both to building material enquiries
 

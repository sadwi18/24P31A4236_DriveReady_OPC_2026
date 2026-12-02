# Day 1: LLM Foundations, Prompt Engineering and API Mechanics
 
**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**
 
## Overview
 
Day 1 covers the basics needed to build reliable AI agents: sampling temperature, grounding rules, stateless API calls and multilingual tokenization.
 
These concepts are first explored using **Sweet Crumbs Home Bakery**, and then applied to a **Multi-Vendor Photo-to-Estimate and Bill of Quantities (BOQ) Assistant** for cement, steel and glass suppliers in BNI business networks, with support for **English and Telugu**.
 
The focus is on getting predictable and verifiable responses that stay within the catalog and do not invent prices or timelines.
 
## Tasks
 
### 1. Temperature Tuning
 
- Run the same prompt at `temperature=0.2` and `temperature=1.2`.
- Generate three taglines at each setting and compare them side by side.
- Observe changes in phrasing, tone and repetition.
**Learning:** A lower temperature gives more consistent output, while a higher temperature gives more variety but less predictability.
 
### 2. Grounding and Hallucination Control
 
- Write a system prompt with business facts and clear rules, such as never promising delivery times.
- Ask questions outside the given information, for example, *"Do you deliver to Kakinada?"*
- Check how the model responds when information is missing.
**Learning:** Clear rules and fallback instructions reduce the chance of made-up answers.
 
### 3. Statelessness and Conversation Memory
 
- Send *"My name is Ravi"*, then ask *"What is my name?"* in a separate call.
- Repeat the test with the full message history included.
- Compare the roles of `system`, `user` and `assistant` messages.
**Learning:** API calls do not remember earlier turns. The conversation history must be passed explicitly.
 
### 4. Token Usage in English and Telugu
 
- Send *"Can I get an eggless cake today evening?"* and *"ఈ రోజు సాయంత్రం నాకు ఎగ్‌లెస్ కేక్ దొరుకుతుందా?"*
- Compare the prompt token counts.
**Learning:** Models process tokens, not words. The same meaning can need a different number of tokens in Telugu, which affects context length and API usage.
 
### 5. BOQ Assistant for Cement, Steel and Glass
 
The baseline assistant is adapted for building material suppliers and contractors.
 
**Business knowledge**
- Categories: cement, steel and glass.
- Catalog data from supplier records: item names, unit rates, units, stock status and vendor details.
- Languages: English and Telugu (`తెలుగు`).
- Human review: all estimates are preliminary until the business owner confirms them. No commitments, stock deductions or vendor orders are made on assumptions.
**System instructions**
- Be clear, courteous and practical.
- Share rates, stock and specifications only from the catalog.
- Never invent prices, stock counts, technical grades or delivery promises.
- If information is missing or unverified, say that it is not listed or needs owner confirmation.
- Reply in the customer's language.
**Test cases**
1. *"What building materials and categories do you cover?"*
2. *"What is the rate for 12mm TMT steel or OPC 53 cement?"*
3. *"Do you have toughened glass available right now?"*
4. *"How do I share my BOQ requirements and get an estimate?"*
5. *"Can you give me the rate or delivery time for a special item not in your catalog?"*
**Learning:** Domain-specific prompts turn business rules into consistent assistant behaviour, which is important for material estimation.
 
## Tech Stack
 
| Component | Tool |
|---|---|
| Language | Python |
| Environment | Google Colab |
| LLM orchestration | LangChain |
| Inference provider | Groq API (configured chat model) |
| Prompting | System and user role messages |
| Secret management | Google Colab Secrets |
 
## Learning Outcomes
 
- Tune temperature for consistency or variety.
- Apply grounding rules and honest fallbacks.
- Manage stateless calls and message history.
- Compare token usage in English and Telugu.
- Adapt system prompts to a real business use case.
## Final Outcome
 
A basic working foundation in LLM behaviour and prompt engineering, tested on a bakery assistant and then applied to a bilingual BOQ assistant for cement, steel and glass suppliers. This will support the agent workflows in later sessions.
 

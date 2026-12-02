# Day 2: Prompt Experiments, JSON Output and Chatbot Memory

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**

## About

Day 2 builds on the LLM basics from Day 1. It has four small experiments based on **Sweet Crumbs Home Bakery**, followed by their use in a BOQ assistant for cement, steel and glass suppliers in BNI networks, in English and Telugu.

## Experiments

### 1. System prompt with and without RULES

Two system prompts are prepared for the bakery, identical except that one has a `RULES` block. Both are asked *"Can you deliver in 1 hour?"* The point is to see whether either version promises something the bakery has not confirmed.

### 2. Few-shot classification

Customer messages are sorted into `ORDER`, `ENQUIRY` or `OTHER`. A few labelled examples are placed in the system prompt, and the classifier is then tested on five new messages, including unclear ones.

### 3. JSON output and parsing

The model is asked to return order details as JSON: customer name, item, quantity, date and eggless preference. The reply is read with `json.loads()` inside a `try/except` block, so that invalid JSON does not crash the program. `json.dumps()` is used to inspect the result.

### 4. Limiting chat memory

With `MAX_TURNS = 2`, only the latest turns are sent to the model. A name is mentioned early in the chat and asked for after a few more messages. This shows the trade-off: shorter history uses fewer tokens, but older details are lost.

## BOQ Assistant

The same ideas are applied to building material enquiries.

- **Catalogue:** item name, category, unit and rate, stored as Python dictionaries.
- **Estimates:** a helper function with a docstring calculates line and total amounts from quantity. The arithmetic is done in Python, not by the model.
- **Languages:** English and Telugu (`తెలుగు`), with figures kept clear in both.
- **Limits:** the assistant does not make up prices, stock, grades or delivery dates. Unlisted or unconfirmed details are referred to the supplier or owner.

### Test cases

1. Rate of a listed cement item, such as OPC 53.
2. Rate of a listed steel item, such as 12mm TMT bar.
3. Availability or specification of toughened glass.
4. Cost estimate for a given quantity.
5. An unlisted item or an unconfirmed price or stock detail.

## Tools Used

- Python on Google Colab
- OpenAI Python SDK with the Groq API
- Google Colab Secrets for API keys

## What This Day Covers

- Writing rules that keep replies within limits
- Classifying messages using examples
- Handling JSON replies safely
- Understanding what a chat memory limit drops
- Combining catalogue data and Python calculations in a BOQ prototype

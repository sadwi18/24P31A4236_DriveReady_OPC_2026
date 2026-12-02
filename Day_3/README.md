# Day 3: Conversational Assistant, Evaluation and Prompt Tuning
 
**Drive Ready – AI Agents | One Person Company (OPC) Initiative**
**Department of Technical Training, Aditya University**
 
## About
 
Day 3 moves from separate prompt experiments to a complete assistant built in **LangChain**, which is then tested and improved. The reference case is **ShopSphere**, an Indian online store for electronics and daily gear. The same approach is then applied to a BOQ assistant for cement, steel and glass suppliers in BNI networks, in English and Telugu.
 
## Tasks
 
### 1. Assistant based on store information
 
The assistant is given ShopSphere's product details and policies, and handles multi-turn questions on price, availability, delivery and policies. When a detail is missing or the matter needs a person, it says so or escalates instead of guessing.
 
### 2. Testing with a CSV file
 
Customer queries are listed in a CSV file with the expected topic or intent and the conditions for passing. A Python script runs each row and records the reply next to the expected behaviour. Failures such as invented details, ignored rules or unclear answers are then reviewed.
 
### 3. Prompt tuning
 
The instructions are revised to fix the failures found in testing, for example vague fallback replies or inconsistent formatting. The same CSV tests are run again to compare results before and after, and to check that nothing which worked earlier has broken.
 
## BOQ Assistant
 
- **Catalogue:** item names, categories, units, rates, stock status and supplier details.
- **Languages:** English and Telugu (`తెలుగు`), with grades, units and prices kept clear.
- **Testing:** CSV cases cover both languages and different materials.
- **Limits:** rates, stock and specifications come only from the approved catalogue. The assistant does not make up prices, stock levels or delivery promises, and no order or delivery is committed without the owner's approval.
## What This Day Covers
 
- Building an assistant that answers from known information
- Testing it repeatedly with the same set of cases
- Improving the prompt based on actual failures
- Applying this to building material enquiries
 

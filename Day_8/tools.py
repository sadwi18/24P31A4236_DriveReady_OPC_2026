import csv
import os
import chromadb
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

# Unit rates (Rs.) per construction material
RATES = {
    "cement": 390,   # per bag
    "steel": 62,     # per kg
    "glass": 145,    # per sqft
}

UNITS = {
    "cement": "bags",
    "steel": "kg",
    "glass": "sqft",
}

BOQ_FIELDS = ["client", "vendor", "material", "qty", "unit", "site_date", "total"]

FAQS = {
    "materials": "We supply Bill of Quantities (BOQ) estimates and material fulfillment for cement (bags), steel (kg), and glass (sqft).",
    "cement": "OPC/PPC cement is estimated per bag. Final vendor batch rates and site delivery schedules require owner confirmation.",
    "steel": "TMT/structural steel is estimated per kg. Final vendor pricing and site unloading terms require owner approval.",
    "glass": "Architectural/toughened glass is estimated per sqft. Final vendor cut-to-size rates and delivery dates require owner approval.",
    "vendors": "We work across multiple approved vendors for cement, steel, and glass. Exact vendor allocation is confirmed by the owner.",
    "boq": "Provide client name, vendor, material (cement, steel, or glass), quantity, and required site date to prepare a BOQ draft.",
    "approval": "No BOQ line item is logged or confirmed until the owner approves it.",
    "billing": "Payment terms, taxes, and final quotes are confirmed by the owner upon approval.",
    "delivery": "Site delivery windows depend on vendor availability and location; please confirm with the owner.",
}

os.makedirs("data", exist_ok=True)
chroma_client = chromadb.PersistentClient(path="data/chroma")
faq_collection = chroma_client.get_or_create_collection(name="boq_multi_vendor_faq")
faq_collection.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values()),
)


def save_boq_item(boq: dict, path: str = "data/boq_items.csv") -> None:
    """Append one owner-approved BOQ line item to the CSV file."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    is_new = not os.path.exists(path)
    row = {field: boq.get(field, "") for field in BOQ_FIELDS}

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=BOQ_FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow(row)


@tool
def get_rate(material: str) -> str:
    """Get the base unit rate and unit of measurement for cement, steel, or glass."""
    key = material.lower().strip()
    if key in RATES:
        return f"Base rate for {key} is Rs. {RATES[key]} per {UNITS[key]}."
    return "Material rate not found. Supported materials: cement, steel, glass."


@tool
def is_open() -> str:
    """Check business desk and estimation hours."""
    return "Estimation & vendor coordination desk is open Monday to Saturday, 9:00 AM to 6:30 PM. Final dispatch requires owner sign-off."


@tool
def search_faq(question: str) -> str:
    """Search Multi-Vendor BOQ Assistant FAQs for materials, vendors, and approval rules."""
    result = faq_collection.query(
        query_texts=[question],
        n_results=3,
    )
    docs = result.get("documents", [[]])[0]
    if docs:
        return "\n".join(docs)
    return "No FAQ match found. Please check with the owner."

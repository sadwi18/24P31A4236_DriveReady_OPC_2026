import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

# Unit rates (Rs.) per material for BOQ estimation
RATES = {
    "cement": 390,   # per bag
    "steel": 62,     # per kg
    "glass": 145,    # per sq.ft
}

UNITS = {
    "cement": "bags",
    "steel": "kg",
    "glass": "sqft",
}

BOQ_FIELDS = ["client", "vendor", "material", "qty", "unit", "site_date", "total"]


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

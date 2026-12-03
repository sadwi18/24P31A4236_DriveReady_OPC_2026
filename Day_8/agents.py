import logging
from typing import Literal, Optional

from langchain.agents import create_agent
from langgraph.types import interrupt
from pydantic import BaseModel, Field

from tools import RATES, UNITS, get_rate, is_open, llm, save_boq_item, search_faq

log = logging.getLogger("team")


class BOQItem(BaseModel):
    client: str = Field(description="Client or project contact name")
    vendor: str = Field(description="Selected supplier or vendor name")
    material: Literal["cement", "steel", "glass"] = Field(
        description="Material type: cement, steel, or glass"
    )
    qty: int = Field(description="Quantity required", ge=1)
    site_date: str = Field(description="Required site date as mentioned by the client")


class BOQCheck(BaseModel):
    complete: bool = Field(
        description="True only when client, vendor, material, qty, and site_date are all provided"
    )
    boq: Optional[BOQItem] = Field(
        default=None,
        description="Fill only when all five BOQ fields are present",
    )


SALES_PROMPT = """
You are the Sales and Estimation Support Agent for a Multi-Vendor BOQ Assistant
serving construction, interiors, and project clients across cement, steel, and glass vendors.

Your responsibilities:
- Answer questions about supported materials (cement, steel, glass), vendors, and policies.
- Always call get_rate before stating or calculating a material's unit rate.
- Use search_faq for policy, vendor, and BOQ process questions.
- Use is_open when asked about operating/estimation hours.
- Collect client name, vendor name, material (cement/steel/glass), quantity, and required site date.
- Politely ask for any missing BOQ details and inform the user that owner approval is required before logging.

Rules:
- Never guess or invent material rates or vendor availability.
- Rely only on tool outputs and verified context.
"""

sales_agent = create_agent(
    model=llm,
    tools=[get_rate, is_open, search_faq],
    system_prompt=SALES_PROMPT,
)

checker = llm.with_structured_output(BOQCheck)


def is_boq_request(message: str) -> bool:
    text = message.lower()
    keywords = [
        "boq",
        "estimate",
        "quote",
        "order",
        "need",
        "want",
        "book",
        "supply",
        "cement",
        "steel",
        "glass",
    ]
    return any(k in text for k in keywords)


def sales(state: dict) -> dict:
    result = sales_agent.invoke({
        "messages": [{"role": "user", "content": state["message"]}]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"],
    }

    if is_boq_request(state["message"]):
        try:
            check = checker.invoke(state["message"])
            if check.complete and check.boq:
                mat = check.boq.material
                qty = check.boq.qty
                b = {
                    **check.boq.model_dump(),
                    "unit": UNITS[mat],
                    "total": RATES[mat] * qty,
                }
                update["boq"] = b
        except Exception:
            log.exception("Could not extract complete BOQ item")

    log.info("sales: boq=%s", update.get("boq"))
    return update


MARKETING_PROMPT = """
You are the Marketing Agent for a Multi-Vendor BOQ Assistant
supporting cement, steel, and glass suppliers and project clients.

Your responsibilities:
- Draft short LinkedIn/WhatsApp/Instagram business updates and service highlights.
- Highlight fast BOQ turnarounds, multi-vendor sourcing, and structured tracking.

Rules:
- Keep drafts concise, clear, and professional.
- Never invent specific discounts, promo codes, or unverified stock guarantees.
- Prepare drafts only for owner review; never publish automatically.
"""


def marketing(state: dict) -> dict:
    post = llm.invoke([
        ("system", MARKETING_PROMPT),
        ("human", state["message"]),
    ]).content

    log.info("marketing: draft prepared")
    return {
        "post": post,
        "reply": "Marketing draft for owner review:\n" + post,
        "done": state.get("done", []) + ["marketing"],
    }


def owner_approval(state: dict) -> dict:
    decision = interrupt({
        "question": "Approve this BOQ line item?",
        "boq": state["boq"],
    })
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}


def operations(state: dict) -> dict:
    b = state["boq"]
    save_boq_item(b)

    summary = (
        f"BOQ SHEET - MULTI-VENDOR ASSISTANT\n"
        f"Client: {b['client']}\n"
        f"Vendor: {b['vendor']}\n"
        f"Material: {b['material']}\n"
        f"Quantity: {b['qty']} {b['unit']}\n"
        f"Site Date: {b['site_date']}\n"
        f"Estimated Total: Rs. {b['total']}"
    )

    log.info("operations: saved BOQ total Rs %s", b["total"])
    return {
        "boq_summary": summary,
        "reply": f"BOQ item approved and logged.\n{summary}",
        "done": state.get("done", []) + ["operations"],
    }


def decline(state: dict) -> dict:
    log.info("decline: owner rejected BOQ item")
    return {
        "reply": "This BOQ line item was not approved for logging right now. The owner will review and follow up."
    }

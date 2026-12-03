from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, RATES, UNITS, save_boq_item


class BOQItem(BaseModel):
    """A Bill of Quantities (BOQ) line item taken from a project/estimate request."""

    client: str = Field(description="Client or project contact name")
    vendor: str = Field(description="Selected supplier or vendor name")
    material: Literal["cement", "steel", "glass"] = Field(
        description="Construction material type"
    )
    qty: int = Field(description="Estimated quantity", ge=1)
    site_date: str = Field(description="Required site delivery date or schedule")


class BOQState(TypedDict, total=False):
    message: str
    boq: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(BOQItem)


def sales(state: BOQState) -> dict:
    item_draft = extractor.invoke(state["message"])
    unit = UNITS[item_draft.material]
    total = RATES[item_draft.material] * item_draft.qty
    return {
        "boq": {
            **item_draft.model_dump(),
            "unit": unit,
            "total": total,
        }
    }


def owner_approval(state: BOQState) -> dict:
    decision = interrupt({
        "question": "Approve this BOQ line item?",
        "boq": state["boq"],
    })
    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


def operations(state: BOQState) -> dict:
    b = state["boq"]
    save_boq_item(b)
    return {
        "reply": (
            f"BOQ Approved & Logged for {b['client']}! "
            f"{b['qty']} {b['unit']} of {b['material']} via {b['vendor']} "
            f"for {b['site_date']} — Est. Rs {b['total']}."
        )
    }


def decline(state: BOQState) -> dict:
    return {
        "reply": "BOQ item not approved for dispatch right now. The owner will review and follow up shortly."
    }


def after_approval(state: BOQState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(BOQState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline",
    },
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())

import json
import logging
from typing import Literal
from typing_extensions import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field

from agents import decline, marketing, operations, owner_approval, sales
from tools import llm

log = logging.getLogger("team")


class TeamState(TypedDict, total=False):
    message: str
    reply: str
    boq: dict
    approved: bool
    boq_summary: str
    post: str
    done: list
    next: str


class Decision(BaseModel):
    next: Literal["marketing", "sales", "operations", "FINISH"]
    reason: str = Field(description="One short reason for this routing choice")


SUPERVISOR_PROMPT = """
You are the Supervisor of the Multi-Vendor BOQ Assistant team.

You coordinate three roles:
1. sales: Handles material/rate/FAQ questions, collects BOQ details (client, vendor, material, qty, site_date), and prepares a complete BOQ draft.
2. marketing: Drafts promotional/service updates for the owner.
3. operations: Logs owner-approved BOQ items (routed through owner_approval first).

Routing rules:
- If the request asks for a social/promotional post or marketing copy, choose marketing.
- If the request is a client inquiry, rate/FAQ question, or BOQ request, choose sales.
- If a complete boq exists and has not been processed yet, choose operations (which runs owner_approval first).
- Once handled, choose FINISH.

Never allow a BOQ item to be saved without owner approval.
"""

decider = llm.with_structured_output(Decision)


def supervisor(state: TeamState) -> dict:
    done = state.get("done", [])

    if "approved" in state:
        nxt, why = "FINISH", "BOQ approval decision completed"
    elif "marketing" in done:
        nxt, why = "FINISH", "Marketing draft completed"
    elif "sales" in done and not state.get("boq"):
        nxt, why = "FINISH", "Inquiry answered or incomplete BOQ noted"
    else:
        summary = {
            "message": state["message"],
            "done": done,
            "has_boq": "boq" in state,
        }
        d = decider.invoke([
            ("system", SUPERVISOR_PROMPT),
            ("human", json.dumps(summary)),
        ])
        nxt, why = d.next, d.reason

    log.info("supervisor -> %s (%s)", nxt, why)
    return {"next": nxt}


def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(TeamState)
builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "operations": "owner_approval",
        "FINISH": END,
    },
)
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline",
    },
)

for node_name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(node_name, "supervisor")

graph = builder.compile(checkpointer=InMemorySaver())

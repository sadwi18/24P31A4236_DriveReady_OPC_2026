import logging
import uuid

from langgraph.errors import GraphRecursionError
from langgraph.types import Command

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

from team import graph

print("MULTI-VENDOR BOQ ASSISTANT")
print("Enter a client BOQ/rate inquiry or marketing prompt. Type 'quit' to exit.")

while True:
    msg = input("\nInput: ").strip()
    if msg.lower() == "quit":
        break

    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15,
    }

    try:
        result = graph.invoke(
            {"message": msg, "done": []},
            config,
        )

        if "__interrupt__" in result:
            b = result["__interrupt__"][0].value["boq"]
            print(
                f"\nOWNER APPROVAL REQUIRED\n"
                f"Client: {b['client']}\n"
                f"Vendor: {b['vendor']}\n"
                f"Material: {b['material']}\n"
                f"Quantity: {b['qty']} {b['unit']}\n"
                f"Site Date: {b['site_date']}\n"
                f"Total: Rs. {b['total']}"
            )
            answer = input("\nApprove BOQ item? yes / no: ").strip()
            result = graph.invoke(Command(resume=answer), config)

        print("\nAssistant:", result["reply"])

    except GraphRecursionError:
        print("Assistant: Request took too many steps. Please try again.")
    except Exception:
        logging.getLogger("team").exception("error")
        print("Assistant: Something went wrong while processing that request.")

import uuid
from langgraph.types import Command
from graph import graph

while True:
    msg = input("\nClient / BOQ Request (or 'quit'): ").strip()

    if msg.lower() == "quit":
        break

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        result = graph.invoke({"message": msg}, config)

        if "__interrupt__" in result:
            b = result["__interrupt__"][0].value["boq"]

            print(
                f"OWNER, approve BOQ? {b['client']} · vendor={b['vendor']} · "
                f"{b['qty']} {b['unit']} {b['material']} · "
                f"date={b['site_date']} · Rs {b['total']}"
            )

            answer = input("yes / no: ").strip()

            result = graph.invoke(Command(resume=answer), config)

        print("Assistant:", result["reply"])

    except Exception as e:
        print(
            "Assistant: Sorry, I couldn't parse that BOQ request. "
            "Please include client name, vendor, material (cement/steel/glass), quantity, and delivery date."
        )
        print("   (error:", e, ")")

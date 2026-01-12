# Config must be imported first to set API keys
import customer_support.config  # noqa: F401

import uuid

from langchain_core.messages import ToolMessage

from customer_support.db import get_db
from customer_support.graph import compile_graph
from customer_support.utils import print_event


def main():
    # Initialize database
    print("Initializing database...")
    get_db()

    # Compile graph
    print("Building graph...")
    graph = compile_graph()

    # Configuration
    thread_id = str(uuid.uuid4())
    config = {
        "configurable": {
            "passenger_id": "3442 587242",
            "thread_id": thread_id,
        },
        "recursion_limit": 100,
    }

    printed = set()

    # Interactive loop
    print("=" * 50)
    print("Swiss Airlines Customer Support Bot")
    print("Type 'quit' or 'exit' to end the conversation")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        # Stream events
        events = graph.stream(
            {"messages": ("user", user_input)}, config, stream_mode="values"
        )
        for event in events:
            print_event(event, printed)

        # Handle interrupts for sensitive actions
        snapshot = graph.get_state(config)
        while snapshot.next:
            try:
                approval = input(
                    "\nDo you approve of the above actions? Type 'y' to continue;"
                    " otherwise, explain your requested changes.\n\n"
                )
            except (EOFError, KeyboardInterrupt):
                approval = "y"

            if approval.strip() == "y":
                result = graph.invoke(None, config)
            else:
                result = graph.invoke(
                    {
                        "messages": [
                            ToolMessage(
                                tool_call_id=event["messages"][-1].tool_calls[0]["id"],
                                content=f"API call denied by user. Reasoning: '{approval}'. Continue assisting, accounting for the user's input.",
                            )
                        ]
                    },
                    config,
                )
            snapshot = graph.get_state(config)


if __name__ == "__main__":
    main()

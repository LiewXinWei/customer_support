# Config must be imported first to set API keys
import customer_support.config  # noqa: F401

import uuid
from customer_support.db import get_db
from customer_support.graph import compile_graph
from customer_support.utils import print_event


def test_conversation():
    """Run a test conversation with the bot."""

    # Initialize
    print("Initializing database...")
    get_db()

    print("Building graph...")
    graph = compile_graph()

    # Config
    thread_id = str(uuid.uuid4())
    config = {
        "configurable": {
            "passenger_id": "3442 587242",
            "thread_id": thread_id,
        },
        "recursion_limit": 100,
    }

    # Test questions
    test_questions = [
        "Hi there, what time is my flight?",
        "What hotels are available in Basel?",
    ]

    printed = set()

    print("\n" + "=" * 50)
    print("RUNNING TEST CONVERSATION")
    print("=" * 50)

    for question in test_questions:
        print(f"\n{'='*50}")
        print(f"USER: {question}")
        print("=" * 50)

        # Stream response
        events = graph.stream(
            {"messages": ("user", question)}, config, stream_mode="values"
        )
        for event in events:
            print_event(event, printed)

        # Auto-approve any sensitive actions for testing
        snapshot = graph.get_state(config)
        while snapshot.next:
            print("\n[AUTO-APPROVING ACTION FOR TEST]")
            graph.invoke(None, config)
            snapshot = graph.get_state(config)

    print("\n" + "=" * 50)
    print("TEST COMPLETE")
    print("=" * 50)


if __name__ == "__main__":
    test_conversation()

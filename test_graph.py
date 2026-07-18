import asyncio
from app.agent.graph import hr_agent_graph
from langchain_core.messages import HumanMessage

async def main():
    print("Testing HR agent graph...")
    config = {"configurable": {"thread_id": "test_1002"}}
    try:
        async for event in hr_agent_graph.astream_events(
            {"messages": [HumanMessage(content="Shortlist top 5 React developers")]},
            config=config,
            version="v2",
        ):
            kind = event["event"]
            if kind == "on_chat_model_stream":
                chunk = event["data"]["chunk"]
                if hasattr(chunk, 'content') and chunk.content:
                    print(chunk.content, end="", flush=True)
            elif kind == "on_tool_start":
                print(f"\n[on_tool_start] {event.get('name')}")
            elif kind == "on_tool_end":
                print(f"\n[on_tool_end] {event.get('name')}")
        print("\n[DONE]")
    except Exception as e:
        print(f"\nGraph Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())

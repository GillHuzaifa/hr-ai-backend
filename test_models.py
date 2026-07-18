import os
import asyncio
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

models_to_test = [
    "llama-3.3-70b-versatile",
    "llama-3.1-70b-versatile",
    "llama3-70b-8192",
    "llama3-8b-8192",
    "llama-3.1-8b-instant",
    "gemma2-9b-it"
]

async def main():
    for m in models_to_test:
        print(f"Testing {m}...")
        try:
            llm = ChatOpenAI(
                model=m,
                temperature=0.1,
                api_key=os.getenv("GROQ_API_KEY", "your-api-key"),
                base_url="https://api.groq.com/openai/v1",
            )
            res = await llm.ainvoke([HumanMessage(content="Say hi")])
            print(f"  [SUCCESS] {res.content}")
        except Exception as e:
            print(f"  [FAILED] {e}")

if __name__ == "__main__":
    asyncio.run(main())

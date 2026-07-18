import asyncio
from app.tools.recruitment import list_job_postings
from app.tools.records import search_employees

async def main():
    print("Testing search_employees...")
    try:
        res = await search_employees.ainvoke({"query": ""})
        print(res)
    except Exception as e:
        print(f"Error in search: {e}")
        
    print("Testing list_job_postings...")
    try:
        res2 = await list_job_postings.ainvoke({})
        print(res2)
    except Exception as e:
        print(f"Error in list: {e}")

if __name__ == "__main__":
    asyncio.run(main())

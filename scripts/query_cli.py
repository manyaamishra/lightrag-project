import argparse
import asyncio
from app.rag_engine import query_text, close_rag

async def main(question: str, mode: str):
    try:
        answer = await query_text(question, mode)
        print(answer)
    finally:
        await close_rag()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--mode", choices=["naive", "local", "global", "hybrid"], default="hybrid")
    args = parser.parse_args()
    asyncio.run(main(args.question, args.mode))

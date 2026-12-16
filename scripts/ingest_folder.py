import asyncio
from app.config import DOCUMENTS_DIR
from app.document_parser import extract_folder
from app.rag_engine import insert_text, close_rag

async def main():
    documents = extract_folder(DOCUMENTS_DIR)
    if not documents:
        print(f"No supported documents found in {DOCUMENTS_DIR.resolve()}")
        return
    try:
        for path, text in documents:
            print(f"Ingesting {path.name} ({len(text)} characters)")
            await insert_text(f"Source: {path.name}\n\n{text}")
        print(f"Ingested {len(documents)} documents.")
    finally:
        await close_rag()

if __name__ == "__main__":
    asyncio.run(main())

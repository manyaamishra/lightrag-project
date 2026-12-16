"""Async LightRAG wrapper using local Ollama models.

LightRAG's public API changes between releases. If imports or constructor
arguments fail, check the installed lightrag-hku version and its matching docs.
"""
import asyncio
from functools import partial
from typing import Optional

from app.config import (
    OLLAMA_HOST, LLM_MODEL, EMBEDDING_MODEL, EMBEDDING_DIM, WORKING_DIR
)

try:
    from lightrag import LightRAG, QueryParam
    from lightrag.llm.ollama import ollama_model_complete, ollama_embed
    from lightrag.utils import EmbeddingFunc
except ImportError as exc:
    raise ImportError(
        "Could not import LightRAG Ollama integration. Check lightrag-hku version "
        "and the import paths documented for that release."
    ) from exc

_rag: Optional[LightRAG] = None
_init_lock = asyncio.Lock()

async def get_rag() -> LightRAG:
    global _rag
    async with _init_lock:
        if _rag is None:
            embedding_func = EmbeddingFunc(
                embedding_dim=EMBEDDING_DIM,
                max_token_size=8192,
                func=partial(
                    ollama_embed,
                    model=EMBEDDING_MODEL,
                    host=OLLAMA_HOST,
                ),
            )
            _rag = LightRAG(
                working_dir=str(WORKING_DIR),
                llm_model_func=partial(
                    ollama_model_complete,
                    host=OLLAMA_HOST,
                    model=LLM_MODEL,
                    options={"num_ctx": 8192},
                ),
                embedding_func=embedding_func,
            )
            await _rag.initialize_storages()
        return _rag

async def insert_text(text: str) -> None:
    rag = await get_rag()
    await rag.ainsert(text)

async def query_text(question: str, mode: str = "hybrid") -> str:
    rag = await get_rag()
    return await rag.aquery(question, param=QueryParam(mode=mode))

async def close_rag() -> None:
    global _rag
    if _rag is not None:
        await _rag.finalize_storages()
        _rag = None

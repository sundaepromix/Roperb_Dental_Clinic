from arq import ArqRedis
from fastapi import Request


async def get_arq(request: Request) -> ArqRedis:
    """FastAPI dependency that yields the Arq Redis pool from app state.

    The pool is created in main.py's lifespan; tests override this dependency.
    """
    return request.app.state.arq_pool

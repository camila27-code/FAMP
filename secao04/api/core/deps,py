from typing import Generator

from sqlalchemy.ext.asyncio import AsyncSession  # type: ignore

from core.database import Session


async def get_session() -> Generator:  # type: ignore
    Session: AsyncSession = Session()

    try:
        yield Session
    finally:
        await Session.close()

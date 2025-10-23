from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.provider import ProviderProfile
from app.models.user import User
from app.api.deps import get_current_user

router = APIRouter()


@router.get("/")
async def list_providers(db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    res = await db.execute(select(ProviderProfile))
    items = res.scalars().all()
    return [
        {
            "id": p.id,
            "user_id": p.user_id,
            "specialty": p.specialty,
        }
        for p in items
    ]

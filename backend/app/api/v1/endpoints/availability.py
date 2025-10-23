from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.availability import ProviderAvailability
from app.models.provider import ProviderProfile
from app.schemas.availability import AvailabilityCreate, AvailabilityRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/", response_model=AvailabilityRead)
async def create_availability(
    payload: AvailabilityCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    provider = await db.get(ProviderProfile, payload.provider_id)
    if not provider:
        raise HTTPException(status_code=404, detail="Provider not found")
    item = ProviderAvailability(
        provider_id=payload.provider_id,
        start_time=payload.start_time,
        end_time=payload.end_time,
        slot_minutes=payload.slot_minutes,
    )
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.get("/", response_model=list[AvailabilityRead])
async def list_availability(
    provider_id: int | None = None,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    stmt = select(ProviderAvailability)
    if provider_id:
        stmt = stmt.where(ProviderAvailability.provider_id == provider_id)
    res = await db.execute(stmt)
    return res.scalars().all()

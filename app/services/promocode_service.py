import json
from datetime import date
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.redis import exists_key, get_cache, set_cache
from app.models.models import PromoCode

class PromoCodeService:
    @staticmethod
    async def create_promocode(db: AsyncSession, data):
        promocode = PromoCode(**data.dict())
        db.add(promocode)
        await db.commit()
        return promocode
    @staticmethod
    async def get_all(db: AsyncSession):
        if await exists_key("promocodes:all"):
            cached = await get_cache("promocodes:all")
            return json.loads(cached)
        result = await db.execute(select(PromoCode))
        promocodes = result.scalars().all()
        return promocodes
    @staticmethod
    async def validate_promo(db: AsyncSession, code: str):
        cached =(f"promo:{code}")
        if await exists_key(cached):
            return json.loads(await get_cache(cached))
        result = await db.execute(select(PromoCode).where(PromoCode.code == code))
        promo = result.scalar_one_or_none()
        if promo is None:
            return None
        elif promo.is_active == False:
            return False
        elif date.today() < promo.valid_from:
            return False
        elif date.today() > promo.valid_until:
            return False
        elif promo.used_count >= promo.max_uses:
            return False
        promo_data = {
            "id": promo.id,
            "code": promo.code,
            "discount_percent": promo.discount_percent,
            "valid_from": str(promo.valid_from),
            "valid_until": str(promo.valid_until),
            "max_uses": promo.max_uses,
            "used_count": promo.used_count,
            "is_active": promo.is_active
        }
        await set_cache(cached, json.dumps(promo_data), ttl = 300)
        return promo

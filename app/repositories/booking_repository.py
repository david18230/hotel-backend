from datetime import date

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Booking


class BookingRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    async def get_booking(self, booking_id: int):
        result = await self.db.execute(select(Booking).where(Booking.id == booking_id))
        return result.scalar_one_or_none()
    async def is_room_available(self, room_id: int, date_in: date, date_out: date) -> bool:
        selected_room = select(func.count(Booking.id)).where(
            Booking.room_id == room_id,
            Booking.date_in < date_out,
            Booking.date_out > date_in,
            Booking.status != "cancelled")
        result = await self.db.execute(selected_room)
        count = result.scalar()
        return count == 0

    async def create(self, booking: Booking) -> Booking:
        self.db.add(booking)
        await self.db.commit()
        await self.db.refresh(booking)
        return booking
    async def delete(self, booking):
        await self.db.delete(booking)
        await self.db.commit()
    async def update(self, booking):
        await self.db.commit()
        await self.db.refresh(booking)
        return booking
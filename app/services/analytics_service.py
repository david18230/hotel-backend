import numpy as np
import pandas as pd
from sqlalchemy import select, create_engine, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import BookingStatus
from app.models.models import Booking

class AnalyticsService:


    @staticmethod
    async def get_average_price(db: AsyncSession) -> float:
        avg_price = select(func.avg(Booking.total_price).where(Booking.status != BookingStatus.CANCELLED))
        result = await db.execute(avg_price)
        return float(result.scalar() or 0)
    @staticmethod
    async def get_max_price(db: AsyncSession):
       max_price = select(func.max(Booking.total_price).where(Booking.status != BookingStatus.CANCELLED))
       result = await db.execute(max_price)
    @staticmethod
    def get_min_price():
        df = AnalyticsService.get_rooms_df()
        prices = df["total_price"].to_numpy()
        return float(np.min(prices))

    @staticmethod
    def get_bookings_status():
        df = AnalyticsService.get_bookings_df()
        return df["status"].value_counts().to_dict()

    @staticmethod
    def get_avg_price_by_type():
        df = AnalyticsService.get_rooms_df()
        return df.groupby('type')["price_per_night"].mean().to_dict()

    @staticmethod
    def get_max_price_by_type():
        df = AnalyticsService.get_rooms_df()
        return df.groupby('type')["price_per_night"].max().to_dict()

    @staticmethod
    def get_min_price_by_type():
        df = AnalyticsService.get_rooms_df()
        return df.groupby('type')["price_per_night"].min().to_dict()

    @staticmethod
    def get_count_type():
        df = AnalyticsService.get_rooms_df()
        return df.groupby('type').size().to_dict()

    @staticmethod
    def get_revenue_by_month():
        df = AnalyticsService.get_bookings_df()
        df['month'] = pd.to_datetime(df['date_in']).dt.month()
        return df.groupby('month')["total_price"].sum().to_dict()

    @staticmethod
    def get_max_revenue_by_month():
        df = AnalyticsService.get_bookings_df()
        df['month'] = pd.to_datetime(df['date_in']).dt.month()
        revenue = df.groupby('month')["total_price"].sum()
        best_revenue = revenue.max()
        revenue_month = revenue.idxmax()
        return {"revenue_month": revenue_month, "best_revenue": best_revenue}

    @staticmethod
    def get_min_revenue_by_month():
        df = AnalyticsService.get_bookings_df()
        df['month'] = pd.to_datetime(df['date_in']).dt.month()
        revenue = df.groupby('month')["total_price"].sum()
        worst_revenue = revenue.min()
        revenue_month = revenue.idxmin()
        return {"revenue_month": revenue_month, "worst_revenue": worst_revenue}
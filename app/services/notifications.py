from abc import ABC, abstractmethod

from loguru import logger
import asyncio
class Notification(ABC):
    async def send(self):
        await asyncio.sleep(5)
        await self._do_send()
    @abstractmethod
    async def _do_send(self):
        pass
class BookingNotification(Notification):
    def __init__(self, user_id, booking_id):
        self.user_id = user_id
        self.booking_id = booking_id
    async def _do_send(self):
        logger.info(f"Уведомление отправлено {self.user_id} о брони #{self.booking_id}")
class WelcomeNotification(Notification):
    def __init__(self, user_id, email):
        self.user_id = user_id
        self.email = email
    async def _do_send(self):
        logger.info(f"Приветственное письмо отправлено на {self.email}")

class PaymentConfirmation(Notification):
    def __init__(self, booking_id, user_id):
        self.booking_id = booking_id
        self.user_id = user_id
    async def _do_send(self):
        logger.info(f"Подтверждение оплаты брони #{self.booking_id} для пользователя #{self.user_id}")

class NotificationFactory():
    @staticmethod
    def create(notif_type: str, **kwargs):
        if notif_type == "booking":
            return BookingNotification(kwargs["user_id"], kwargs["booking_id"])
        elif notif_type == "welcome":
            return WelcomeNotification(kwargs["user_id"], kwargs["email"])
        elif notif_type == "payment":
            return PaymentConfirmation(kwargs["booking_id"], kwargs["user_id"])
        else:
            raise ValueError(f"Неизвестное уведомление: {notif_type}")


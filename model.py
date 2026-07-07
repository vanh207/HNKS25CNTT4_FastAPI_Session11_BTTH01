from database import Base 
from sqlalchemy import Integer, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

class ParkingModel(Base):
    __tablename__ = "parking_slots"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    slot_code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    zone_name: Mapped[str] = mapped_column(String(255), nullable= False)
    max_weight: Mapped[int] = mapped_column(Integer, nullable=False)
    is_available: Mapped[bool] = mapped_column(Boolean, default=1)
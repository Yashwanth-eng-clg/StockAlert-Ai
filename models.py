
from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    DateTime
)

from database import Base


class Medicine(Base):
    __tablename__ = "medicines"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), nullable=False, index=True)

    category = Column(String(100), nullable=False)

    manufacturer = Column(String(150), nullable=True)

    quantity = Column(Integer, default=0, nullable=False)

    minimum_stock = Column(Integer, default=10, nullable=False)

    unit_price = Column(Float, default=0.0, nullable=False)

    expiry_date = Column(Date, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Medicine {self.name}>"

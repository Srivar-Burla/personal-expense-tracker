from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    datetime = Column(DateTime, nullable=False)
    category = Column(String, nullable=False)
    payment_medium = Column(String, nullable=False)
    payment_source = Column(String, nullable=True)
    notes = Column(String, nullable=True)
from sqlalchemy import Column, Integer, String, Date
from app.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)
    expiry_date = Column(Date, nullable=False)
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class GasStation(Base):
    __tablename__ = "gas_stations"
    
    id = Column(Integer, primary_key=True, index=True)
    cnpj = Column(String(18), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    street = Column(String(255), nullable=False)
    number = Column(String(20), nullable=True)
    complement = Column(String(100), nullable=True)
    neighborhood = Column(String(100), nullable=False)
    zip_code = Column(String(10), nullable=False)
    region = Column(String(2), nullable=False)  # Sigla da região
    state = Column(String(2), nullable=False)   # Sigla do estado
    city = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relacionamento com preços
    fuel_prices = relationship("FuelPrice", back_populates="gas_station")

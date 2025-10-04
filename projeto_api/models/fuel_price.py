from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class FuelPrice(Base):
    __tablename__ = "fuel_prices"
    
    id = Column(Integer, primary_key=True, index=True)
    gas_station_id = Column(Integer, ForeignKey("gas_stations.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    collection_date = Column(Date, nullable=False)
    sale_price = Column(Float, nullable=False)
    purchase_price = Column(Float, nullable=True)
    brand = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relacionamentos
    gas_station = relationship("GasStation", back_populates="fuel_prices")
    product = relationship("Product", back_populates="fuel_prices")

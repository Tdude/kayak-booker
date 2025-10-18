from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    bookings = relationship("Booking", back_populates="user")

class Kayak(Base):
    __tablename__ = "kayaks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    kayak_type = Column(String)
    description = Column(Text)
    capacity = Column(Integer)
    length = Column(Float)
    width = Column(Float)
    weight = Column(Float)
    material = Column(String)
    skill_level = Column(String)
    image_url = Column(String)
    price_2_3h = Column(Float)
    price_1day = Column(Float)
    price_weekend = Column(Float)
    price_per_day = Column(Float)
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    bookings = relationship("Booking", back_populates="kayak")

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    kayak_id = Column(Integer, ForeignKey("kayaks.id"), nullable=False)
    customer_name = Column(String, nullable=False)
    customer_email = Column(String, nullable=False)
    customer_phone = Column(String)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    rental_type = Column(String, nullable=False)
    total_price = Column(Float, nullable=False)
    payment_status = Column(String, default="pending")
    payment_intent_id = Column(String)
    booking_status = Column(String, default="confirmed")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="bookings")
    kayak = relationship("Kayak", back_populates="bookings")

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    is_admin: bool
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class KayakCreate(BaseModel):
    name: str
    kayak_type: Optional[str] = None
    description: Optional[str] = None
    capacity: Optional[int] = None
    length: Optional[float] = None
    width: Optional[float] = None
    weight: Optional[float] = None
    material: Optional[str] = None
    skill_level: Optional[str] = None
    price_2_3h: float
    price_1day: float
    price_weekend: float
    price_per_day: float

class KayakUpdate(BaseModel):
    name: Optional[str] = None
    kayak_type: Optional[str] = None
    description: Optional[str] = None
    capacity: Optional[int] = None
    length: Optional[float] = None
    width: Optional[float] = None
    weight: Optional[float] = None
    material: Optional[str] = None
    skill_level: Optional[str] = None
    price_2_3h: Optional[float] = None
    price_1day: Optional[float] = None
    price_weekend: Optional[float] = None
    price_per_day: Optional[float] = None
    is_available: Optional[bool] = None

class KayakResponse(BaseModel):
    id: int
    name: str
    kayak_type: Optional[str]
    description: Optional[str]
    capacity: Optional[int]
    length: Optional[float]
    width: Optional[float]
    weight: Optional[float]
    material: Optional[str]
    skill_level: Optional[str]
    image_url: Optional[str]
    price_2_3h: float
    price_1day: float
    price_weekend: float
    price_per_day: float
    is_available: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    kayak_id: int
    customer_name: str
    customer_email: EmailStr
    customer_phone: Optional[str] = None
    start_date: datetime
    end_date: datetime
    rental_type: str

class BookingResponse(BaseModel):
    id: int
    kayak_id: int
    customer_name: str
    customer_email: str
    customer_phone: Optional[str]
    start_date: datetime
    end_date: datetime
    rental_type: str
    total_price: float
    payment_status: str
    booking_status: str
    created_at: datetime
    kayak: KayakResponse
    
    class Config:
        from_attributes = True

from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from datetime import datetime, timedelta
from typing import List
import os
import shutil
import uuid

from database import engine, get_db, Base
from models import User, Kayak, Booking
from schemas import (
    UserCreate, UserLogin, UserResponse, Token,
    KayakCreate, KayakUpdate, KayakResponse,
    BookingCreate, BookingResponse
)
from auth import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, get_current_admin_user
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Kayak Booking System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.post("/api/auth/register", response_model=Token)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(user_data.password)
    user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name,
        is_admin=False
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    access_token = create_access_token(data={"sub": user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.from_orm(user)
    }

@app.post("/api/auth/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token = create_access_token(data={"sub": user.email})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.from_orm(user)
    }

@app.get("/api/auth/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@app.post("/api/auth/create-admin")
async def create_admin(db: Session = Depends(get_db)):
    admin_email = "admin@kayak.com"
    existing_admin = db.query(User).filter(User.email == admin_email).first()
    if existing_admin:
        return {"message": "Admin already exists"}
    
    admin = User(
        email=admin_email,
        hashed_password=get_password_hash("admin123"),
        full_name="Admin User",
        is_admin=True
    )
    db.add(admin)
    db.commit()
    return {"message": "Admin created", "email": admin_email, "password": "admin123"}

@app.get("/api/kayaks", response_model=List[KayakResponse])
async def get_kayaks(db: Session = Depends(get_db)):
    kayaks = db.query(Kayak).filter(Kayak.is_available == True).all()
    return kayaks

@app.get("/api/kayaks/{kayak_id}", response_model=KayakResponse)
async def get_kayak(kayak_id: int, db: Session = Depends(get_db)):
    kayak = db.query(Kayak).filter(Kayak.id == kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    return kayak

@app.post("/api/kayaks", response_model=KayakResponse)
async def create_kayak(
    kayak_data: KayakCreate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    kayak = Kayak(**kayak_data.dict())
    db.add(kayak)
    db.commit()
    db.refresh(kayak)
    return kayak

@app.put("/api/kayaks/{kayak_id}", response_model=KayakResponse)
async def update_kayak(
    kayak_id: int,
    kayak_data: KayakUpdate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    kayak = db.query(Kayak).filter(Kayak.id == kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    
    for field, value in kayak_data.dict(exclude_unset=True).items():
        setattr(kayak, field, value)
    
    db.commit()
    db.refresh(kayak)
    return kayak

@app.delete("/api/kayaks/{kayak_id}")
async def delete_kayak(
    kayak_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    kayak = db.query(Kayak).filter(Kayak.id == kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    
    db.delete(kayak)
    db.commit()
    return {"message": "Kayak deleted"}

@app.post("/api/kayaks/{kayak_id}/upload-image")
async def upload_kayak_image(
    kayak_id: int,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    kayak = db.query(Kayak).filter(Kayak.id == kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = f"uploads/{unique_filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    kayak.image_url = f"/uploads/{unique_filename}"
    db.commit()
    
    return {"image_url": kayak.image_url}

def check_booking_conflict(db: Session, kayak_id: int, start_date: datetime, end_date: datetime, exclude_booking_id: int = None):
    query = db.query(Booking).filter(
        Booking.kayak_id == kayak_id,
        Booking.booking_status == "confirmed",
        or_(
            and_(Booking.start_date <= start_date, Booking.end_date > start_date),
            and_(Booking.start_date < end_date, Booking.end_date >= end_date),
            and_(Booking.start_date >= start_date, Booking.end_date <= end_date)
        )
    )
    
    if exclude_booking_id:
        query = query.filter(Booking.id != exclude_booking_id)
    
    return query.first() is not None

@app.get("/api/kayaks/{kayak_id}/availability")
async def check_kayak_availability(
    kayak_id: int,
    start_date: datetime,
    end_date: datetime,
    db: Session = Depends(get_db)
):
    kayak = db.query(Kayak).filter(Kayak.id == kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    
    has_conflict = check_booking_conflict(db, kayak_id, start_date, end_date)
    return {"available": not has_conflict}

@app.post("/api/bookings", response_model=BookingResponse)
async def create_booking(booking_data: BookingCreate, db: Session = Depends(get_db)):
    kayak = db.query(Kayak).filter(Kayak.id == booking_data.kayak_id).first()
    if not kayak:
        raise HTTPException(status_code=404, detail="Kayak not found")
    
    if check_booking_conflict(db, booking_data.kayak_id, booking_data.start_date, booking_data.end_date):
        raise HTTPException(status_code=400, detail="Kayak not available for selected dates")
    
    total_price = 0
    if booking_data.rental_type == "2-3h":
        total_price = kayak.price_2_3h
    elif booking_data.rental_type == "1day":
        total_price = kayak.price_1day
    elif booking_data.rental_type == "weekend":
        total_price = kayak.price_weekend
    else:
        days = (booking_data.end_date - booking_data.start_date).days
        total_price = kayak.price_per_day * days
    
    booking = Booking(
        kayak_id=booking_data.kayak_id,
        customer_name=booking_data.customer_name,
        customer_email=booking_data.customer_email,
        customer_phone=booking_data.customer_phone,
        start_date=booking_data.start_date,
        end_date=booking_data.end_date,
        rental_type=booking_data.rental_type,
        total_price=total_price,
        payment_status="pending"
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    
    return booking

@app.get("/api/bookings", response_model=List[BookingResponse])
async def get_bookings(
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    bookings = db.query(Booking).all()
    return bookings

@app.get("/api/bookings/{booking_id}", response_model=BookingResponse)
async def get_booking(
    booking_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@app.post("/api/bookings/{booking_id}/payment")
async def update_payment_status(
    booking_id: int,
    payment_intent_id: str,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    booking.payment_status = "completed"
    booking.payment_intent_id = payment_intent_id
    db.commit()
    
    return {"message": "Payment successful"}

@app.get("/")
async def root():
    return {"message": "Kayak Booking System API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

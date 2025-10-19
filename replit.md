# Kayak Booking System

## Overview
My initial Replit project: A standalone, with a little luck, iframe-embeddable kayak rental booking system built with FastAPI (backend) and SvelteKit with Tailwind CSS (frontend). The system allows customers/club members to browse kayaks, view detailed specifications, and book rentals while admins can manage the kayak inventory and view bookings.

## Project Architecture

### Backend (FastAPI)
- **Location:** `/backend`
- **Framework:** FastAPI with Python 3.11
- **Database:** PostgreSQL (Replit-managed)
- **Port:** 8000

**Key Files:**
- `main.py` - Main FastAPI application with all API endpoints
- `models.py` - SQLAlchemy database models (User, Kayak, Booking)
- `schemas.py` - Pydantic schemas for request/response validation
- `auth.py` - JWT authentication utilities and decorators
- `database.py` - Database connection and session management
- `uploads/` - Directory for kayak images

### Frontend (SvelteKit + Tailwind)
- **Location:** `/frontend`
- **Framework:** SvelteKit with TypeScript
- **Styling:** Tailwind CSS
- **Port:** 5000

**Key Files:**
- `src/routes/+page.svelte` - Home page with kayak catalog
- `src/routes/admin/+page.svelte` - Admin login page
- `src/routes/admin/dashboard/+page.svelte` - Admin dashboard for kayak and booking management
- `src/routes/book/[id]/+page.svelte` - Booking form page
- `src/lib/api.ts` - API client for backend communication
- `src/lib/stores.ts` - Svelte stores for user authentication state

## Features Implemented

### Core Features ✅
1. **Kayak Management (Admin)**
   - Add/edit/delete kayaks
   - Upload kayak images
   - Set technical specifications (length, width, weight, material, skill level, capacity)
   - Configure pricing for different rental types

2. **Kayak Catalog (Public)**
   - Grid view of available kayaks
   - Click to view detailed specifications
   - Filter by availability
   - Responsive design

3. **Booking System**
   - Four rental types: 2-3 hours, 1 day, weekend, custom days
   - Automatic date range calculation
   - Conflict detection (prevents double-booking)
   - Price calculation based on rental type

4. **Authentication**
   - Admin login with JWT tokens
   - Protected admin routes
   - Session persistence via localStorage

5. **Admin Dashboard**
   - View all kayaks
   - View all bookings with customer details
   - Manage kayak inventory

### Pending Features 🚧
1. **Stripe Payment Integration** - For secure payment processing
2. **Email Confirmations** - Send booking confirmations to customers

## Database Schema

### Users Table
- id, email, hashed_password, full_name, is_admin, created_at

### Kayaks Table
- id, name, kayak_type, description, capacity, length, width, weight, material, skill_level
- image_url, price_2_3h, price_1day, price_weekend, price_per_day
- is_available, created_at

### Bookings Table
- id, user_id, kayak_id, customer_name, customer_email, customer_phone
- start_date, end_date, rental_type, total_price
- payment_status, payment_intent_id, booking_status, created_at

## How to Use

### Admin Access
1. First run: Visit `http://localhost:8000/api/auth/create-admin` to create admin user
   - Email: admin@kayak.com
   - Password: admin123
2. Login at `/admin`
3. Add kayaks with images and specifications
4. View and manage bookings

### Customer Flow
1. Browse kayaks on home page
2. Click "Details" to see full specifications
3. Click "Book Now" to start booking
4. Fill in customer information and select rental type
5. Confirm booking

## Iframe Embedding
The application is configured for iframe embedding:
- CORS enabled for all origins
- Frontend configured with `host: 0.0.0.0` in vite.config.ts
- Responsive design works in iframe contexts

## Environment Variables
- `DATABASE_URL` - PostgreSQL connection string (auto-configured by Replit)
- `SESSION_SECRET` - JWT secret key (auto-configured by Replit)
- `VITE_API_URL` - Backend API URL for frontend (defaults to http://localhost:8000)

## Development Notes
- Backend uses SQLAlchemy ORM for database operations
- Frontend uses SvelteKit's file-based routing
- Images stored locally in `/backend/uploads/`
- Authentication uses JWT with Bearer tokens
- Booking conflict detection prevents overlapping reservations

## Recent Changes (October 18, 2025)
- Initial project setup
- Implemented core booking system with all rental types
- Created admin dashboard with kayak management
- Added booking conflict prevention
- Configured workflows for auto-start
- **Security Fix**: Enforced SESSION_SECRET requirement (fails fast if not set)
- **Bug Fix**: Fixed 2-3 hour rental timestamps to preserve time components

## Next Steps
1. Integrate Stripe for payment processing
2. Add email service (SendGrid/Resend) for booking confirmations
3. Enhance UI with loading states and better error handling
4. Add booking cancellation feature
5. Implement customer portal to view their bookings

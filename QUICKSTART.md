# Quick Start Guide

## Getting Started

Both the backend and frontend are already running! You can access the application through the webview panel.

### Step 1: Create Admin Account

Visit this URL to create your admin account:
```
http://localhost:8000/api/auth/create-admin
```

This will create an admin user with:
- Email: `admin@kayak.com`
- Password: `admin123`

**Important:** Change this password after first login!

### Step 2: Login as Admin

1. Click the "Admin Login" link on the home page
2. Use the credentials above to login
3. You'll be redirected to the admin dashboard

### Step 3: Add Kayaks

1. In the admin dashboard, click "Add New Kayak"
2. Fill in the kayak details:
   - Name, type, description
   - Technical specs (length, width, weight, material, skill level)
   - Pricing for each rental type (2-3h, 1 day, weekend, custom per day)
3. Upload a kayak image (optional but recommended)
4. Click "Save"

### Step 4: Test a Booking

1. Go back to the home page
2. Browse your kayaks
3. Click "Book Now" on any kayak
4. Fill in customer information
5. Select rental type:
   - **2-3 hours**: Requires start date and time
   - **1 day**: Requires start date (ends next day)
   - **Weekend**: Requires start date (2-day rental)
   - **Custom**: Specify number of days
6. Click "Confirm Booking"

### Step 5: View Bookings

1. Login as admin
2. Click the "Bookings" tab
3. See all bookings with customer details, dates, and payment status

## Iframe Embedding

To embed this booking system in your website, use:

```html
<iframe 
  src="YOUR_REPLIT_URL" 
  width="100%" 
  height="800px" 
  frameborder="0"
  style="border: none;"
></iframe>
```

Replace `YOUR_REPLIT_URL` with your Replit project's public URL.

## API Endpoints

The backend API is available at `http://localhost:8000`:

- `GET /api/kayaks` - Get all available kayaks
- `GET /api/kayaks/{id}` - Get specific kayak details
- `POST /api/bookings` - Create a new booking
- `POST /api/auth/login` - Admin login
- And many more (see backend/main.py for full list)

## Next Steps (Optional Enhancements)

1. **Add Stripe Payments**: Integrate with payment processing
2. **Email Confirmations**: Send booking confirmations to customers
3. **Customer Portal**: Let customers view/manage their bookings
4. **Booking Cancellations**: Add refund workflow

## Troubleshooting

- **Backend not starting?** Check that SESSION_SECRET is set (it should be auto-configured)
- **Frontend not loading?** Make sure port 5000 is accessible
- **Can't login?** Make sure you created the admin user first
- **Image upload not working?** Check file size (keep under 5MB)

Enjoy your kayak booking system! 🛶

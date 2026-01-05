# Maharashtra Metro Booking System 🚇

A comprehensive metro ticket booking web application built with Flask, featuring digital wallet, payment gateway, time-sensitive QR tickets, and email delivery.

## ✨ Features

### Core Functionality
- 🎫 **Online Ticket Booking** - Book metro tickets with travel date and time
- 💳 **Digital Wallet** - Topup wallet and pay instantly
- 💰 **Multiple Payment Options** - Wallet, Credit/Debit Card, UPI, Net Banking (Demo)
- 📱 **QR Code Tickets** - Time-sensitive QR codes for contactless entry
- ⏱️ **Smart Expiry** - Tickets valid for 30 minutes from scheduled travel time
- 📧 **Email Delivery** - Automatic ticket delivery via email with PDF attachment
- 📄 **PDF Generation** - Download professional PDF tickets
- 🎯 **Live Ticket Status** - Real-time status tracking (Live/Expired)

### User Features
- 👤 **User Authentication** - Secure registration and login
- 📊 **Dashboard** - Overview of wallet balance, active tickets, bookings
- 🎫 **My Tickets** - View all tickets with status and countdown timers
- 💳 **Wallet Management** - Topup, transaction history
- 📍 **Route Information** - Journey duration and station details

### Technical Features
- ⚡ **Real-time Countdown** - JavaScript timers for ticket expiry
- 🎨 **Modern UI/UX** - Premium gradient design with smooth animations
- 📱 **Responsive Design** - Works on all devices
- 🔒 **Secure Payments** - Password hashing and session management
- 💾 **SQLite Database** - Lightweight and portable

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**
   ```bash
   cd metro_advanced
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Email (Optional but recommended)**
   - Copy `.env.example` to `.env`
     ```bash
     copy .env.example .env
     ```
   - Edit `.env` and add your email credentials (see Email Configuration section)

4. **Initialize Database**
   The database will be automatically created on first run

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   Navigate to: `http://localhost:5000`

## 📧 Email Configuration

To enable email ticket delivery:

### Using Gmail (Recommended for testing)

1. **Enable 2-Factor Authentication**
   - Go to your Google Account settings
   - Security → 2-Step Verification → Turn on

2. **Generate App Password**
   - Visit: https://myaccount.google.com/apppasswords
   - Select app: Mail
   - Select device: Other (Custom name) → "Metro App"
   - Click Generate
   - Copy the 16-character password

3. **Update .env file**
   ```env
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USE_TLS=True
   MAIL_USERNAME=your-email@gmail.com
   MAIL_PASSWORD=xxxx-xxxx-xxxx-xxxx  # Your app password
   MAIL_DEFAULT_SENDER=your-email@gmail.com
   ```

### Alternative Email Providers

The app supports any SMTP provider. Update `.env` accordingly:
- **Outlook**: smtp-mail.outlook.com (Port 587)
- **Yahoo**: smtp.mail.yahoo.com (Port 587)
- **SendGrid**: smtp.sendgrid.net (Port 587)

**Note:** Email functionality is optional. The app works fully without it, you just won't receive ticket emails.

## 📖 Usage Guide

### For New Users

1. **Register**
   - Click "Register" in the navbar
   - Provide username, email, and password
   - A wallet is automatically created with ₹0 balance

2. **Topup Wallet**
   - Go to "Wallet" page
   - Click "Add Money"
   - Enter amount (₹1 - ₹10,000)
   - Submit (instant topup - no actual payment in demo)

3. **Book Ticket**
   - Click "Book Ticket"
   - Select boarding point and destination
   - Choose travel date and time
   - Select number of passengers
   - Choose ticket type (Single/Return) and day (Weekday/Weekend)
   - Click "Proceed to Payment"

4. **Make Payment**
   - Choose payment method:
     - **Wallet** - Instant payment (requires sufficient balance)
     - **Card/UPI/Net Banking** - Demo payment (no actual transaction)
   - Complete payment

5. **View Ticket**
   - After successful payment, view your ticket
   - QR code is displayed with countdown timer
   - Download PDF or email ticket to yourself
   - Go to "My Tickets" to see all your tickets

### Ticket Status

- **🟢 LIVE** - Ticket is valid and can be used
- **🔴 EXPIRED** - Ticket has expired (30 mins after travel time)
- **⏳ PENDING** - Payment pending or not confirmed

### Pricing

| Day Type | Single Journey | Return Journey |
|----------|---------------|----------------|
| Weekday  | ₹19           | ₹34            |
| Weekend  | ₹13           | ₹24            |

*Final price = Base price × Number of  passengers*

## 🗺️ Available Routes

- **PMC** ↔ Garware College (8 min)
- **Garware College** ↔ Nashik Phata (12 min)
- **Nashik Phata** ↔ Sant Tukaram Nagar (10 min)
- **PMC** ↔ Nashik Phata (20 min)
- **Garware College** ↔ Sant Tukaram Nagar (22 min)
- **PMC** ↔ Sant Tukaram Nagar (30 min)

## 🗄️ Database Schema

### Tables

**users**
- id, username (unique), email (unique), password (hashed), is_admin, created_at

**wallets**
- id, user_id, balance, created_at, updated_at

**wallet_transactions**
- id, user_id, type (credit/debit), amount, description, created_at

**bookings**
- id, user_id, source, destination, passengers, ticket_type, day_type
- total_price, travel_date, travel_time, duration_minutes
- expires_at, qr_code_data, status, payment_id, created_at

**payments**
- id, booking_id, user_id, amount, payment_method, status
- transaction_id, created_at

## 🎨 UI/UX Highlights

- **Modern Gradient Design** - Vibrant purple gradient backgrounds
- **Card-based Layouts** - Clean, organized information display
- **Smooth Animations** - Hover effects and transitions
- **Real-time Updates** - Live countdown timers
- **Responsive Grid** - Adapts to all screen sizes
- **Status Color Coding** - Visual feedback for ticket status
- **Flash Messages** - User-friendly notifications
- **Glassmorphism Effects** - Modern blurred navbar

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication
- SQL injection protection (parameterized queries)
- CSRF protection (Flask built-in)
- Secure transaction ID generation

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite3
- **QR Code**: python-qrcode, Pillow
- **PDF**: ReportLab
- **Email**: Flask-Mail
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6)
- **Authentication**: Werkzeug Security

## 📁 Project Structure

```
metro_advanced/
├── app.py                 # Main Flask application
├── metro.db              # SQLite database
├── requirements.txt      # Python dependencies
├── .env.example         # Environment config template
├── templates/           # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── booking.html
│   ├── payment.html
│   ├── payment_success.html
│   ├── wallet.html
│   ├── my_tickets.html
│   ├── ticket.html
│   └── admin.html
└── static/              # Static assets
    ├── style.css        # Main stylesheet
    └── script.js        # Client-side JavaScript
```

## 🐛 Troubleshooting

### Email not sending
- Check `.env` configuration
- Verify SMTP credentials
- For Gmail, ensure app password is used (not regular password)
- Check spam folder

### Database errors
- Delete `metro.db` and restart the app (fresh database will be created)
- Ensure write permissions in project directory

### QR code not generating
- Ensure `qrcode` and `pillow` are installed
- Check Python version (3.7+)

### Port already in use
- Change port in `app.py`: `app.run(debug=True, port=5001)`

## 🚀 Deployment Tips

For production deployment:

1. **Change Secret Key**
   ```python
   app.secret_key = 'generate-a-strong-random-key'
   ```

2. **Disable Debug Mode**
   ```python
   app.run(debug=False)
   ```

3. **Use Production Database**
   - Consider PostgreSQL or MySQL for production
   - Update database configuration

4. **Use Production Email Service**
   - SendGrid, Mailgun, or Amazon SES
   - More reliable than Gmail SMTP

5. **Add HTTPS**
   - Use SSL certificate
   - Nginx or Apache as reverse proxy

6. **Environment Variables**
   - Store all secrets in environment variables
   - Never commit `.env` file

## 📝 License

This project is created for educational purposes.

## 👨‍💻 Developer Notes

### Adding New Stations
Edit `stations` dictionary in `app.py`:
```python
stations = {
    'station_key': 'Station Display Name',
    # Add more stations
}
```

Add route duration in `route_durations`:
```python
route_durations = {
    ('station1', 'station2'): minutes,
}
```

### Customizing Ticket Validity
Change expiry time in `process_payment()` function:
```python
expires_at = travel_datetime + datetime.timedelta(minutes=30)  # Change 30 to desired minutes
```

### Modifying Pricing
Update `ticket_prices` in `app.py`:
```python
ticket_prices = {
    'weekday': {'single': 19, 'return': 34},
    'weekend': {'single': 13, 'return': 24}
}
```

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📞 Support

For issues or questions, please create an issue in the project repository.

---

**Happy Traveling with Maharashtra Metro! 🚇**

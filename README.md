# TerraTrek - Travel Booking Application 🌍✈️

A full-featured travel booking web application built with **Django** and **Tailwind CSS**. TerraTrek allows users to browse travel packages, book trips, manage their bookings, and maintain their customer profiles with an intuitive and responsive user interface.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Key Functionalities](#key-functionalities)
- [Database Schema](#database-schema)
- [API Endpoints](#api-endpoints)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

TerraTrek is a modern travel booking platform designed to streamline the process of discovering, booking, and managing travel packages. The application provides a seamless experience for users to explore various travel destinations, book tickets, view their bookings, and manage their customer profiles.

**Target Users:**
- Travelers looking to book trips
- Travel agencies managing bookings
- Administrators overseeing trips and bookings

## ✨ Features

### User-Facing Features
- **🏖️ Trip Discovery & Browsing**: Browse available trips with detailed information
- **📅 Smart Trip Exploration**: Filter and explore trips by categories and seasons
- **🎫 Easy Ticket Booking**: Intuitive booking system for single or multiple tickets
- **👤 User Authentication**: Secure registration and login system
- **💼 Customer Profiles**: Create and manage customer profiles with personal details
- **📸 Profile Photo Upload**: Add and update profile pictures
- **📝 Booking Management**: View, edit, and cancel bookings
- **🔐 Order History**: Track all past and current bookings
- **📱 Responsive Design**: Fully responsive interface optimized for all devices

### Admin Features
- **🚀 Trip Management**: Create, edit, and delete trips
- **📊 Booking Overview**: Monitor all bookings and their statuses
- **👥 Customer Management**: Manage customer information and profiles
- **🏷️ Trip Categories**: Organize trips by seasonal packages and categories
- **📈 Admin Dashboard**: Comprehensive booking and trip statistics

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Django 5.0.2 |
| **Frontend** | Tailwind CSS 3, HTML5, JavaScript |
| **Database** | SQLite (Development) / PostgreSQL (Production-ready) |
| **Forms** | Django Crispy Forms with Tailwind |
| **Image Processing** | Pillow 10.2.0 |
| **Environment Management** | Python-dotenv |
| **Server** | Django Development Server / Gunicorn (Production) |

## 📁 Project Structure

```
TrvelBooking/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── README.md                          # Project documentation
├── db.sqlite3                         # SQLite database (dev)
│
├── booking/                           # Main Django app
│   ├── migrations/                    # Database migrations
│   │   ├── 0001_initial.py
│   │   ├── 0002_customer_profile_photo.py
│   │   ├── 0003_create_customer_profiles.py
│   │   └── 0004_seed_seasonal_package_trips.py
│   ├── static/
│   │   └── js/                        # JavaScript utilities
│   │       ├── local_bookings.js
│   │       ├── my_bookings.js
│   │       ├── trip_detail_booking.js
│   │       └── trips_explorer.js
│   ├── models.py                      # Database models (Trip, Customer, Ticket)
│   ├── views.py                       # Application views and logic
│   ├── urls.py                        # URL routing
│   ├── forms.py                       # Django forms
│   ├── admin.py                       # Django admin configuration
│   ├── signals.py                     # Django signals
│   ├── trip_categories.py             # Trip categorization logic
│   ├── apps.py
│   ├── tests.py
│   └── __init__.py
│
├── media/                             # User-uploaded files
│   ├── profile_photos/                # Customer profile pictures
│   └── trips/                         # Trip images
│
├── static/                            # Static files
│   └── js/
│       ├── local_bookings.js
│       ├── my_bookings.js
│       ├── trip_detail_booking.js
│       └── trips_explorer.js
│
├── templates/                         # HTML templates
│   ├── base.html                      # Base template (navbar, footer)
│   ├── home.html                      # Home page
│   ├── booking/
│   │   ├── trip_list.html             # Browse trips
│   │   ├── trip_detail.html           # Trip details & booking
│   │   ├── edit_trip.html             # Admin: edit trip
│   │   ├── ticket_list.html           # My bookings
│   │   └── profile.html               # Customer profile
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   └── trips/
│       └── trip_list.html             # Alternative trip listing
│
└── travel_booking/                    # Django project configuration
    ├── settings.py                    # Project settings
    ├── urls.py                        # Main URL routing
    ├── wsgi.py                        # WSGI configuration
    ├── asgi.py                        # ASGI configuration
    └── __init__.py
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10+
- pip (Python package manager)
- Git
- Virtual environment tool (venv)

### Step-by-Step Setup

#### 1. **Clone the Repository**
```bash
git clone https://github.com/RACHUU16/TerraTrek-TravelBookingApplication.git
cd TerraTrek-TravelBookingApplication
```

#### 2. **Create Virtual Environment**
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

#### 4. **Apply Database Migrations**
```bash
python manage.py migrate
```

#### 5. **Create Superuser (Admin Account)**
```bash
python manage.py createsuperuser
# Follow the prompts to set username, email, and password
```

#### 6. **Load Sample Data (Optional)**
```bash
# The migration 0004 automatically seeds seasonal package trips
# Additional fixtures can be loaded if needed
```

#### 7. **Run Development Server**
```bash
python manage.py runserver
```

The application will be available at: **http://localhost:8000**

#### 8. **Start Tailwind CSS Build** (In a separate terminal)
```bash
# Ensure virtual environment is activated
python manage.py tailwind start
```

### Environment Variables (Optional)
Create a `.env` file in the project root for sensitive configuration:
```
DEBUG=True
SECRET_KEY=your-django-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 📖 Usage

### For Users

1. **Register**: Create a new account via the registration page
2. **Browse Trips**: Explore available travel packages on the trips page
3. **View Details**: Click on a trip to see detailed information
4. **Book Tickets**: Select number of passengers and confirm booking
5. **Manage Bookings**: View your bookings in "My Bookings"
6. **Profile Management**: Update your profile information and photo

### For Admins

1. **Access Admin Panel**: Navigate to `/admin/` and login with superuser credentials
2. **Manage Trips**: Add, edit, or delete trips
3. **View Bookings**: Monitor all customer bookings and their status
4. **Manage Customers**: View and manage customer profiles
5. **Update Status**: Change booking status (Pending, Confirmed, Cancelled)

## 🔑 Key Functionalities

### 1. **Trip Management**
- Create new trips with destination, dates, pricing, and capacity
- Upload trip images for visual appeal
- Edit trip details
- Categorize trips by season (Summer, Winter, Monsoon, Spring)
- Track trip creation and modification timestamps

### 2. **Booking System**
- Book multiple tickets in a single transaction
- Automatic price calculation based on quantity
- Booking status tracking (Pending, Confirmed, Cancelled)
- Booking history with timestamps
- Capacity validation to prevent overbooking

### 3. **Customer Management**
- User authentication with Django's built-in system
- Detailed customer profiles with:
  - Date of birth
  - Phone number
  - Address
  - Profile photo
- Profile customization and updates

### 4. **Smart Trip Exploration**
- Categorize trips by seasonal packages
- Filter trips based on destination
- Sort trips by date and price
- Responsive trip cards with key information

### 5. **Interactive UI/UX**
- JavaScript utilities for enhanced user experience
- Local booking calculations
- Real-time trip detail updates
- Responsive design for mobile, tablet, and desktop

## 📊 Database Schema

### Trip Model
```python
- id: Auto-generated primary key
- title: CharField (max_length=200)
- description: TextField
- destination: CharField (max_length=200)
- start_date: DateField
- end_date: DateField
- price: DecimalField (max_digits=10, decimal_places=2)
- image: ImageField (upload_to='trips/')
- max_participants: IntegerField (default=20)
- created_at: DateTimeField (auto_now_add=True)
- updated_at: DateTimeField (auto_now=True)
```

### Customer Model
```python
- id: Auto-generated primary key
- user: OneToOneField(User) - Links to Django User
- date_of_birth: DateField
- phone_number: CharField (max_length=15)
- address: TextField
- profile_photo: ImageField (upload_to='profile_photos/')
- created_at: DateTimeField (auto_now_add=True)
- updated_at: DateTimeField (auto_now=True)
```

### Ticket Model
```python
- id: Auto-generated primary key
- trip: ForeignKey(Trip) - Reference to Trip
- customer: ForeignKey(Customer) - Reference to Customer
- booking_date: DateTimeField (auto_now_add=True)
- number_of_tickets: IntegerField (default=1)
- total_price: DecimalField (auto-calculated)
- status: CharField (choices: pending, confirmed, cancelled)
```

## 🔌 API Endpoints

### Authentication Routes
- `POST /register/` - User registration
- `POST /login/` - User login
- `GET /logout/` - User logout

### Trip Routes
- `GET /trips/` - List all trips
- `GET /trips/<id>/` - Trip details and booking page
- `POST /trips/<id>/book/` - Book a trip
- `GET /trips/<id>/edit/` - Admin edit trip
- `POST /trips/<id>/edit/` - Save trip edits

### Booking Routes
- `GET /bookings/` - View user's bookings
- `GET /bookings/<id>/` - Booking details
- `POST /bookings/<id>/cancel/` - Cancel booking
- `POST /bookings/<id>/edit/` - Edit booking

### Profile Routes
- `GET /profile/` - View customer profile
- `POST /profile/` - Update profile
- `GET /profile/edit/` - Edit profile
- `POST /profile/upload-photo/` - Upload profile photo

### Admin Routes
- `GET /admin/` - Django admin panel
- `GET /admin/booking/` - Manage bookings
- `GET /admin/trip/` - Manage trips
- `GET /admin/customer/` - Manage customers

## 🔮 Future Enhancements

### Planned Features
1. **Payment Integration**
   - Stripe or PayPal integration for secure payments
   - Invoice generation and email receipts

2. **Advanced Search & Filtering**
   - Search by destination, date range, price range
   - Filter by trip duration, difficulty level, activity type

3. **User Reviews & Ratings**
   - Customer reviews and star ratings for trips
   - Review moderation system

4. **Email Notifications**
   - Booking confirmation emails
   - Trip reminder emails
   - Cancellation notifications

5. **Analytics Dashboard**
   - Trip booking statistics
   - Revenue tracking
   - Customer analytics

6. **Multi-language Support**
   - Internationalization (i18n)
   - Multiple language options

7. **Mobile App**
   - Native mobile applications for iOS and Android
   - Cross-platform synchronization

8. **Social Features**
   - Share trips on social media
   - Wishlist functionality
   - Group bookings

9. **API & Integration**
   - RESTful API for third-party integrations
   - GraphQL support

10. **Performance Optimization**
    - Caching strategies
    - CDN integration
    - Image optimization

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the Repository**
   ```bash
   Click "Fork" on GitHub
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Your Changes**
   - Maintain code style and conventions
   - Write meaningful commit messages

4. **Commit Your Changes**
   ```bash
   git commit -m "Add feature: description of changes"
   ```

5. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Describe your changes clearly
   - Link any related issues

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support & Contact

For issues, questions, or suggestions:
- **GitHub Issues**: Open an issue on the [GitHub repository](https://github.com/RACHUU16/TerraTrek-TravelBookingApplication/issues)
- **Email**: Your contact email here
- **LinkedIn**: Your LinkedIn profile

## 🙏 Acknowledgments

- Django community for the excellent framework
- Tailwind CSS for the utility-first styling approach
- All contributors and testers
- Inspiration from modern travel booking platforms

---

**Last Updated**: June 2026

**Version**: 1.0.0

**Status**: Active Development ✅

Made with ❤️ by the TerraTrek Team

Visit http://127.0.0.1:8000 to see the application. 
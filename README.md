# Movie Ticket Booking System

A comprehensive Django REST API for managing movie ticket bookings with JWT authentication, seat management, and real-time availability tracking.

## ✨ Features

- **User Authentication**: Secure JWT-based authentication system
- **Movie Management**: Add and manage movie listings
- **Show Scheduling**: Create and manage movie shows with different screens
- **Seat Booking**: Real-time seat availability and booking system
- **Booking Management**: View and cancel bookings
- **API Documentation**: Interactive Swagger UI and ReDoc documentation
- **Data Validation**: Comprehensive input validation and error handling

## 🏗️ System Architecture

### Models
- **Movie**: Movie information (title, duration)
- **Show**: Movie show details (screen, date/time, total seats)
- **Booking**: User bookings (seat number, status, timestamps)
- **User**: Django's built-in user model with JWT authentication

### API Endpoints
- `POST /api/signup/` - User registration
- `POST /api/login/` - User authentication
- `GET /api/movies/` - List all movies
- `GET /api/movies/{id}/shows/` - Get shows for a specific movie
- `POST /api/shows/{id}/book/` - Book a seat
- `GET /api/my-bookings/` - Get user's bookings
- `POST /api/bookings/{id}/cancel/` - Cancel a booking

## 🚀 Quick Start

### Prerequisites
- Python 3.13.7
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <https://github.com/singh-gaurav04/Movie_Ticket_booking_system.git>
   cd movie-ticket-booking-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Load sample data (optional)**
   ```bash
   python manage.py load_sample_data
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`

## 📚 API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: http://127.0.0.1:8000/swagger/
- **API Schema**: http://127.0.0.1:8000/api/schema/

### Database
The project uses SQLite by default.

## 📱 Usage Examples

### 1. User Registration
```bash
curl -X POST http://127.0.0.1:8000/api/signup/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "Gaurav__04",
    "email": "gaurav26lnct@gmail.com",
    "password": "securepassword123",
    "password_confirm": "securepassword123",
    "first_name": "Gaurav",
    "last_name": "Singh"
  }'
```

### 2. User Login
```bash
curl -X POST http://127.0.0.1:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "Gaurav__04",
    "password": "securepassword123"
  }'
```

### 3. Get Movies
```bash
curl -X GET http://127.0.0.1:8000/api/movies/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Book a Seat
```bash
curl -X POST http://127.0.0.1:8000/api/shows/1/book/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "seat_number": 5
  }'
```


## 📁 Project Structure

```
movie-ticket-booking-system/
├── bookings/                    # Main app
│   ├── management/
│   │   └── commands/
│   │       └── load_sample_data.py
│   ├── migrations/              # Database migrations
│   ├── models.py               # Data models
│   ├── serializers.py          # API serializers
│   ├── urls.py                 # App URL patterns
│   ├── views.py                # API views
│   └── admin.py                # Admin interface
├── movie_booking_system/       # Project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL patterns
│   └── wsgi.py                 # WSGI configuration
├── requirements.txt            # Python dependencies
├── manage.py                   # Django management script
└── README.md                   # This file
```

### 📸 Screenshots

| ![Signup ](media/signup.png) |
| ![Login](media/login.png) |
| ![moviesList](media/movies.png) |
| ![shows](media/shows.png) |
| ![swagger](media/swagger.png) |

```

#### Database Schema Visualization
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│    User     │    │    Movie    │    │    Show     │
├─────────────┤    ├─────────────┤    ├─────────────┤
│ id (PK)     │    │ id (PK)     │    │ id (PK)     │
│ username    │    │ title       │    │ movie_id(FK)│
│ email       │    │ duration    │    │ screen_name │
│ password    │    │ created_at  │    │ date_time   │
│ created_at  │    │ updated_at  │    │ total_seats │
└─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │
       │                   │                   │
       │                   │                   │
       └───────────────────┼───────────────────┘
                           │
                    ┌─────────────┐
                    │   Booking   │
                    ├─────────────┤
                    │ id (PK)     │
                    │ user_id(FK) │
                    │ show_id(FK) │
                    │ seat_number │
                    │ status      │
                    │ created_at  │
                    └─────────────┘
```


**Happy Booking! 🎭🍿**

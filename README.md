

# Event Hub API

A scalable backend API for the **Event Hub** platform, built with Django and Django REST Framework.  
The system provides a complete backend foundation for managing events, users, memberships, vendors, bookings, tickets, payments, notifications, and role-based access control.

The API is designed to support web and mobile applications while maintaining secure authentication, modular architecture, and extensible business logic.

---

## 🚀 Features

- User authentication and account management
- JWT-based authentication
- OTP verification and email-based account activation
- Role-based access control (RBAC)
- Event creation and management
- Event registration and attendee management
- Vendor profile and service booking management
- Ticket generation and management
- Payment processing workflow
- Notification system
- API documentation with OpenAPI/Swagger
- Modular Django application structure

---

## 🛠 Tech Stack

### Backend
- **Python**
- **Django 6.0.3**
- **Django REST Framework 3.16.1**

### Authentication & Security
- **Djoser** — User authentication endpoints
- **Simple JWT** — Token-based authentication
- Custom permissions and role management

### API Documentation
- **DRF Spectacular** — OpenAPI schema generation
- Swagger UI documentation

### Database
- SQLite (development)
- PostgreSQL recommended for production

---

## 📂 Project Structure

```

backend/
│
├── apps/
│   ├── accounts/
│   │   ├── User model
│   │   ├── Authentication
│   │   ├── Roles & permissions
│   │   ├── OTP verification
│   │   └── Email services
│   │
│   ├── events/
│   │   ├── Event management
│   │   ├── Event lifecycle
│   │   ├── Registrations
│   │   └── Analytics
│   │
│   ├── vendors/
│   │   ├── Vendor profiles
│   │   └── Vendor bookings
│   │
│   ├── tickets/
│   │   ├── Ticket generation
│   │   └── Ticket management
│   │
│   ├── payments/
│   │   ├── Payment workflows
│   │   └── Transaction handling
│   │
│   └── notifications/
│       └── User notifications
│
├── config/
├── templates/
│   └── email/
│
├── manage.py
└── requirements.txt

````

---

# ⚙️ Installation & Setup

## 1. Clone the repository

```bash
git clone https://github.com/cylvenda/event-hub-api.git

cd event-hub-backend
````

---

## 2. Create and activate virtual environment

### Linux / macOS

```bash
python -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=
DEBUG=True

DOMAIN=
SITE_NAME=

CORS_ALLOWED_ORIGINS=

EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
DEFAULT_FROM_EMAIL=
```

---

## 5. Apply database migrations

```bash
python manage.py migrate
```

---

## 6. Create super user

```bash
python manage.py createsuperuser
```

---

## 7. Run development server

```bash
python manage.py runserver
```

The API will be available at:

```
http://127.0.0.1:8000/
```

---

# 📚 API Documentation

Once the server is running, API documentation is available at:

### OpenAPI Schema

```
/api/schema/
```

### Swagger UI

```
/api/swagger/
```

---

# 🔐 Authentication

The system uses JWT authentication.

Authentication flow:

1. User registers an account
2. OTP verification is completed
3. User receives authentication tokens
4. Access protected resources using JWT tokens

Example:

```
Authorization: Bearer <access_token>
```

---

# 👥 User Roles

Event Hub supports multiple user roles:

| Role        | Responsibility                                |
| ----------- | --------------------------------------------- |
| Attendee    | Browse events, register, manage tickets       |
| Organizer   | Create and manage events                      |
| Vendor      | Provide event services and manage bookings    |
| Admin       | Manage users, events, and platform operations |
| Super Admin | Full system control                           |

---

# 📧 Email System

Email templates are stored in:

```
templates/email/
```

Supported email features:

* Account verification
* OTP delivery
* Invitation emails
* Notifications

---

# 🧪 Development Commands

Run tests:

Check project issues:

```bash
python manage.py check
```

Create migrations:

```bash
python manage.py makemigrations
```

---
---

# 📌 Project Information

**Project:** Event Hub Backend  
**Purpose:** Backend API for the Event Hub platform  
**Framework:** Django REST Framework  
**Architecture:** RESTful API  
**Status:** Under Development

---

## 

## Author && Development Team

Developed and maintained by the Event Hub development team.

## NOTE
```
🔒 Project Access

This repository contains the backend services for the Event Hub platform and is intended for authorized developers only.

Please do not redistribute, copy, or modify this code without permission.
```
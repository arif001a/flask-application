# Arif Mechanics - TV Repair Appointment System

A professional Flask-based web application for managing TV repair appointments at "Arif Mechanics" shop. This system allows clients to book appointments and enables admin to manage and approve/reject requests based on availability.

## 🌟 Features

### Client Features
- **User Registration**: Create a new account
- **User Login**: Secure login with session management
- **Book Appointment**: Request appointment with TV details and preferred date/time
- **View Appointments**: Track all your appointment requests and their status
- **Status Tracking**: Pending → Accepted/Rejected → Completed

### Admin Features
- **Admin Dashboard**: Overview of all appointments by status
- **Statistics**: Quick stats on pending, accepted, rejected, and completed appointments
- **Manage Requests**: Review and approve/reject appointment requests
- **Add Notes**: Add notes when rejecting appointments
- **Mark Complete**: Mark appointments as completed

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Authentication**: Flask-Login
- **Forms**: WTForms with validation

## 📋 Requirements

- Python 3.8+
- pip

## 🚀 Installation & Setup

### Step 1: Navigate to Project
```bash
cd d:\arif_repos\flask-application
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Create Admin Account
```bash
python create_admin.py
```

### Step 5: Run the Application
```bash
python app.py
```

Access at `http://localhost:5000`

## 📱 User Guide

### For Clients
1. Register with your details
2. Login to your account
3. Book an appointment by filling TV model, problem description, and preferred date/time
4. Track appointment status on your dashboard
5. Accept or check admin notes for rejections

### For Admin
1. Login with admin credentials
2. Review pending appointment requests
3. Accept or reject appointments
4. Add notes when rejecting
5. Mark appointments as completed

## 📁 Project Structure

```
flask-application/
├── app.py
├── config.py
├── models.py
├── forms.py
├── create_admin.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── client_dashboard.html
│   ├── book_appointment.html
│   ├── appointment_detail.html
│   ├── admin_dashboard.html
│   ├── reject_appointment.html
│   ├── 404.html
│   └── 500.html
└── static/
    ├── css/style.css
    └── js/script.js
```

## 🔐 Security Features

- Password hashing
- CSRF protection
- SQL injection prevention via ORM
- XSS protection
- Role-based access control

## 🔧 Troubleshooting

**Database locked**: Delete `arif_mechanics.db` and restart

**Port in use**: Edit app.py to use a different port

**Template not found**: Ensure templates folder exists

## 📧 Support

For issues contact Arif Mechanics directly.

---

**TV Repair Appointment System | Arif Mechanics © 2026**
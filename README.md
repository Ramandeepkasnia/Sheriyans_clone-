# Sheryians Clone - Educational Project

## 📚 Project Purpose

This project was created **for educational purposes only** to test and demonstrate full-stack web development skills. The objective was to build a functional clone of the Sheryians learning platform to showcase the ability to design, develop, and deploy a complete web application from scratch.

**Disclaimer:** This is a learning project created to practice web development concepts and is not intended for commercial use or production deployment.

---

## 🎯 Project Overview

**Sheryians Clone** is a Django-based learning management system (LMS) that allows users to:
- Browse and explore courses
- Enroll in courses
- Manage user accounts (signup/signin)
- View detailed course information
- Access course materials and content

---

## 🏗️ Project Structure

### Core Applications

#### **1. `accounts/`**
Handles user authentication and account management
- User signup and signin functionality
- User profile management
- Authentication views and URLs
- User models and forms

**Key Files:**
- `models.py` - User account models
- `views.py` - Authentication views
- `urls.py` - Account routing

#### **2. `courses/`**
Manages course content and enrollments
- Course creation and management
- Course listings and details
- Student enrollment functionality
- Course metadata (description, instructors, etc.)

**Key Files:**
- `models.py` - Course and enrollment models
- `views.py` - Course display and enrollment views
- `urls.py` - Course routing
- `templates/courses/` - HTML templates for course pages

#### **3. `sheryians_clone/` (Main Project)**
Django project configuration and settings
- Project settings and configuration
- URL routing
- WSGI/ASGI configuration
- Main views

**Key Files:**
- `settings.py` - Django settings
- `urls.py` - Root URL configuration
- `views.py` - Project-level views

### Static & Media Files

- **`static/`** - Static assets (CSS, JavaScript, fonts, images)
  - `css/` - Stylesheets for different pages
  - `js/` - JavaScript files (including libraries like axios, intlTelInput)
  - `fonts/` - Custom fonts
  - `images/` - Image assets

- **`media/`** - User-uploaded content
  - `courses/` - Course-related media files

### Templates

- **`template/`** - Base HTML templates
  - `base.html` - Base template with layout
  - `home.html` - Homepage
  - `signin.html` - Sign-in page
  - `signup.html` - Sign-up page
  - `includes/` - Reusable template components
    - `navbar.html` - Navigation bar
    - `footer.html` - Footer component

---

## 🛠️ Tech Stack

### Backend
- **Framework:** Django (Python)
- **Database:** SQLite (default)
- **Server:** Django Development Server / WSGI

### Frontend
- **HTML/CSS/JavaScript**
- **Libraries:** 
  - Axios (for API calls)
  - intlTelInput (for international phone input)
  - html2canvas (for canvas/screenshot functionality)

### Database Migrations
- Django ORM with migration system
- Courses and account-related models

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd sheryians_clone
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin account):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server:**
   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://127.0.0.1:8000/`

---

## 📝 Database Models

### Accounts App
- User authentication and profile management
- Built on Django's built-in User model

### Courses App
- **Course Model:** Stores course information (title, description, instructor, etc.)
- **Enrollment Model:** Tracks student enrollments in courses

---

## 📂 Key Features Implemented

✅ User authentication (signup/signin)
✅ Course browsing and listing
✅ Course detail pages
✅ Course enrollment system
✅ Responsive UI with CSS styling
✅ Database persistence with SQLite
✅ Admin panel for content management

---

## 🔧 Development Notes

- **Database:** Uses SQLite for simplicity; can be configured for PostgreSQL in production
- **Static Files:** CSS and JavaScript files are organized by page/feature
- **Media Files:** User uploads are stored in the `media/` directory
- **Migrations:** Database schema changes are managed through Django migrations

---

## 📚 Learning Outcomes

This project demonstrates:
- Full-stack web application development
- Django framework mastery (models, views, templates, URLs)
- Database design and management
- Frontend integration with HTML/CSS/JavaScript
- User authentication and authorization
- MVC (Model-View-Controller) architecture
- RESTful concepts and API integration

---

## ⚠️ Limitations & Future Improvements

- Currently uses SQLite (not suitable for production)
- No payment gateway integration for premium courses
- Limited deployment optimization
- Potential improvements:
  - Add video streaming functionality
  - Implement progress tracking
  - Add review/rating system
  - Email notifications
  - Advanced search and filtering

---

## 📄 License

This project is for **educational purposes only**. It is a learning exercise and should not be used for commercial purposes without proper licensing and rights.

---

## 👤 Author Notes

This project was built as a learning exercise to practice:
- Full-stack development skills
- Django framework implementation
- Database design
- Frontend-backend integration
- Project structure and organization

**Created:** January 2026  
**Purpose:** Educational skill demonstration

---

## 📞 Support & Feedback

This is an educational project. For questions or improvements, refer to the course materials and Django documentation.

**Useful Resources:**
- [Django Documentation](https://docs.djangoproject.com/)
- [Python Official Documentation](https://www.python.org/doc/)
- [HTML/CSS/JavaScript MDN Docs](https://developer.mozilla.org/)

---

**Happy Learning! 🎓**

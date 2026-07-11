# Step Store – Smart Shoe Advertisement

## Project Description

Step Store – Smart Shoe Advertisement is a Django-based web application for managing shoe information. It provides a simple interface to view, add, update, and delete shoe records stored in a MySQL database.

The project is intended as a beginner-friendly CRUD application demonstrating Django models, views, templates, routing, and database integration.

---

# Features

- Display all shoe records
- Add new shoe details
- Edit existing shoe information
- Delete shoe records
- MySQL database integration
- Django template-based user interface
- Static CSS styling
- Django ORM for database operations

---

# Screenshots

If screenshots are available, place them inside a folder such as:

```
screenshots/
```

Then reference them here, for example:

```
screenshots/home.png
screenshots/admin-panel.png
screenshots/edit-page.png
```

---

# System Architecture

```text
User
   │
   ▼
Django Templates
   │
   ▼
Django Views
   │
   ▼
Django ORM
   │
   ▼
MySQL Database
   │
   ▼
Response to User
```

---

# Technology Stack

## Frontend

- HTML
- CSS

## Backend

- Django 5

## Database

- MySQL

## Programming Language

- Python

## Framework

- Django

## Libraries

- Django ORM

## Development Tools

- Git
- Python Virtual Environment

---

# Project Structure

```text
Step-Store-Smart-Shoe-Advertise/

└── PythonProject/
    └── pro/
        ├── app/
        │   ├── migrations/
        │   ├── admin.py
        │   ├── apps.py
        │   ├── models.py
        │   ├── tests.py
        │   ├── urls.py
        │   └── views.py
        │
        ├── Template/
        │   ├── index.html
        │   ├── admin-panel.html
        │   └── editcourse.html
        │
        ├── Static/
        │   └── CSS/
        │       └── style.css
        │
        ├── pro/
        │   ├── settings.py
        │   ├── urls.py
        │   ├── asgi.py
        │   └── wsgi.py
        │
        ├── manage.py
        └── db.sqlite3
```

---

# Prerequisites

Install the following before running the project:

- Python 3.10 or later
- pip
- MySQL Server
- Git
- Virtual Environment (recommended)

---

# Installation

## 1. Clone the Repository

```bash
git clone <repository-url>
```

```bash
cd Step-Store-Smart-Shoe-Advertise/PythonProject/pro
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install django
pip install mysqlclient
```

Or install from `requirements.txt` if one is available.

---

# Configuration

Update the database configuration in:

```
pro/settings.py
```

Example:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "YOUR_DATABASE_NAME",
        "USER": "YOUR_USERNAME",
        "PASSWORD": "YOUR_PASSWORD",
        "HOST": "localhost",
        "PORT": "3306",
    }
}
```

Do **not** commit personal credentials to version control.

---

# Database

This project uses MySQL.

Create your own database before running migrations.

Example:

```sql
CREATE DATABASE your_database_name;
```

After updating `settings.py`, run:

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

The project should connect to your own MySQL database.

---

# Running the Project

Start the development server:

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

# API Documentation

This project does not expose REST APIs.

It uses Django template rendering for user interaction.

---

# Usage

Typical workflow:

1. Open the home page.
2. View all available shoe records.
3. Add a new shoe entry.
4. Edit an existing shoe.
5. Delete unwanted records.
6. Updated information is stored in the MySQL database.

---

# How It Works

1. The user opens the application.
2. Django routes the request to the appropriate view.
3. The view communicates with the Django ORM.
4. The ORM reads or updates records in MySQL.
5. The result is rendered using HTML templates.
6. The browser displays the updated page.

---

# Environment Variables

This project currently stores database settings directly in `settings.py`.

For better security, consider using environment variables.

Example:

```env
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
SECRET_KEY=your_secret_key
DEBUG=True
```

---

# Troubleshooting

## MySQL connection failed

- Verify MySQL is running.
- Check database name.
- Check username and password.
- Confirm the port number.

---

## ModuleNotFoundError

Install required packages:

```bash
pip install django
pip install mysqlclient
```

---

## Migration Errors

Delete incorrect migrations only if appropriate for development, then run:

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

## Port Already in Use

Run on another port:

```bash
python manage.py runserver 8001
```

---

## Static Files Not Loading

Run:

```bash
python manage.py collectstatic
```

(if required for deployment)

Ensure static paths are correctly configured.

---

# Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

# Future Enhancements

- User authentication
- Product images
- Search functionality
- Filtering and sorting
- Pagination
- Responsive UI improvements
- Admin dashboard enhancements
- REST API support
- Product categories
- Form validation improvements
- Unit tests
- Docker support
- Environment-based configuration

---

# License

No license file is currently included.

Consider adding an appropriate open-source license such as MIT, Apache-2.0, or GPL.

---

# Author

**Name**

```
Mamidi Joseph
```

**GitHub**

```
https://github.com/mamidi80
```

**LinkedIn**

```
https://www.linkedin.com/in/mamidi-joseph
```

**Email**

```
mrjoseph569@gmail.com ,mamidijoseph9@gmail.com
```

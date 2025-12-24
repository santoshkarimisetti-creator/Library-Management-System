# 📚 Library Management System

A comprehensive web-based Library Management System built with Django that allows administrators to manage books, students, and book lending operations efficiently.

## 🌟 Features

### **For Administrators:**
- ✅ Complete book management (Add, Edit, Delete, View books)
- ✅ Student management (View, Delete students)
- ✅ Book issuing system with automatic due dates
- ✅ Book return management
- ✅ Dashboard with overview of library operations
- ✅ Secure authentication system

### **For Students:**
- ✅ User registration and login
- ✅ View personal issued books
- ✅ Track book due dates
- ✅ Account management

## 🛠️ Technology Stack

- **Backend:** Django 5.0.6
- **Frontend:** HTML, CSS, Bootstrap 4.3.1
- **Database:** SQLite3
- **Authentication:** Django's built-in authentication system
- **Python Version:** 3.12+ recommended

## 📋 Prerequisites

Before setting up the project, ensure you have:

- Python 3.8 or higher installed
- pip (Python package installer)
- Git (optional, for cloning)

## 🚀 Installation & Setup Guide

### **Step 1: Download/Clone the Project**

If you received the project as a ZIP file:
1. Extract the ZIP file to your desired location
2. Open terminal/command prompt
3. Navigate to the project directory:
```bash
cd path/to/librarymanagement/lms
```

If cloning from Git:
```bash
git clone <repository-url>
cd librarymanagement/lms
```

### **Step 2: Install Required Packages**

Install all required Python packages:

```bash
pip install django==5.0.6
pip install mysqlclient
pip install mysql-connector-python
```

**Alternative: Install from requirements file (if available):**
```bash
pip install -r requirements.txt
```

### **Step 3: Database Setup**

The project is configured to use SQLite database (no additional setup required).

Apply database migrations:
```bash
python manage.py migrate
```

### **Step 4: Create Superuser Account**

Create an admin account to access the admin panel:
```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin credentials.

### **Step 5: Run the Development Server**

Start the Django development server:
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## 🎯 How to Use

### **Accessing the Application:**

1. **Homepage:** http://127.0.0.1:8000/
2. **Admin Panel:** http://127.0.0.1:8000/admin/
3. **Admin Login:** http://127.0.0.1:8000/adminlogin
4. **Student Login:** http://127.0.0.1:8000/studentlogin
5. **Student Registration:** http://127.0.0.1:8000/studentsignup

### **Demo Accounts (Pre-configured):**

**Admin Account:**
- Username: `superadmin`
- Password: `admin123`

**Student Account:**
- Username: `testStudent`
- Password: `test123`

### **Admin Features:**

1. **Book Management:**
   - Add new books: `/addbook`
   - View all books: `/viewbook`
   - Edit/Delete books from the book list

2. **Student Management:**
   - View all students: `/viewstudent`
   - Delete students if needed

3. **Book Issuing:**
   - Issue books to students: `/issuebook`
   - View all issued books: `/viewissuedbook`
   - Return books from the issued books list

### **Student Features:**

1. **Account Management:**
   - Register new account via student signup
   - Login to personal dashboard

2. **Book Tracking:**
   - View personal issued books: `/viewissuedbookbystudent`
   - Check due dates and book status

## 📁 Project Structure

```
librarymanagement/lms/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── db.sqlite3               # SQLite database file
├── librarymanagement/       # Main project directory
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI configuration
├── library/                 # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Django forms
│   ├── admin.py             # Admin configuration
│   └── migrations/          # Database migrations
├── templates/               # HTML templates
│   └── library/             # App-specific templates
├── static/                  # Static files (CSS, JS, Images)
│   └── images/              # Application images
└── README.md                # This file
```

## 🔧 Troubleshooting

### **Common Issues & Solutions:**

1. **"Module not found" errors:**
   ```bash
   pip install <missing-module-name>
   ```

2. **Database errors:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Port already in use:**
   ```bash
   python manage.py runserver 8001
   ```

4. **Static files not loading:**
   ```bash
   python manage.py collectstatic
   ```

### **If you get permission errors on Windows:**
- Run command prompt as Administrator
- Or use: `py` instead of `python`

## 🔑 Important URLs

| Feature | URL | Access Level |
|---------|-----|--------------|
| Homepage | `/` | Public |
| Admin Login | `/adminlogin` | Admin |
| Student Login | `/studentlogin` | Student |
| Student Signup | `/studentsignup` | Public |
| Add Book | `/addbook` | Admin Only |
| View Books | `/viewbook` | Admin Only |
| Issue Book | `/issuebook` | Admin Only |
| View Issued Books | `/viewissuedbook` | Admin Only |
| My Issued Books | `/viewissuedbookbystudent` | Student Only |
| Admin Panel | `/admin` | Superuser Only |

## 🚪 Logout

- Click the "LOGOUT" button in the navigation bar
- Works for both admin and student dashboards
- Redirects to homepage after logout

## 📧 Support

If you encounter any issues:

1. Check the terminal/command prompt for error messages
2. Ensure all required packages are installed
3. Verify Python version compatibility
4. Check if the development server is running

## 🔒 Security Notes

- Change default passwords in production
- Use environment variables for sensitive settings
- Enable HTTPS in production deployment
- Regular database backups recommended

## 📝 Development Notes

- The project uses SQLite for development (easy setup)
- Can be configured for MySQL/PostgreSQL in production
- Django Debug mode is enabled (disable in production)
- Static files served by Django dev server (use web server in production)

---

**Enjoy using the Library Management System! 📚✨**
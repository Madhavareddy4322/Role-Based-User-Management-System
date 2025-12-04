# 🔐 Role-Based User Management System

A full-stack web application built using **Django**, **Bootstrap 5**, and **SQLite**, demonstrating secure **authentication**, **authorization**, and **role-based access control (RBAC)** for Admin, Manager, and Normal User roles.

---

## 🚀 Features

### 🔑 Authentication & Authorization
- Secure **login**, **logout**, and **registration**
- Password hashing & session-based authentication
- Role-based access restrictions (Admin / Manager / User)

### 🧩 Role-Based Control
- **Admin** – Full access: create, view, edit, delete users  
- **Manager** – Can view dashboard and users, but cannot modify  
- **Normal User** – Can view and edit own profile only  

### 🧮 Admin Dashboard
- Displays total users, role counts, and recent registrations
- Quick links to manage users and view stats

### 🧑‍💻 Manage Users (CRUD)
- Create new users manually  
- Edit user roles and activation status  
- Delete users with confirmation  
- Search users by username, email, or role

### 👤 Profile Management
- View and edit personal profile details  
- Flash messages for feedback and updates

### 🖥️ Clean UI
- Responsive design built with **Bootstrap 5**
- Custom navigation bar, hero section, and styled dashboard cards

### 📄 Extra Pages
- About, Contact, Help, Privacy Policy, and Terms of Service

---

## 🏗️ Tech Stack

| Layer | Technologies |
|-------|---------------|
| **Frontend** | HTML5, CSS3, Bootstrap 5, JavaScript |
| **Backend** | Python (Django Framework) |
| **Database** | SQLite / MySQL |
| **Auth** | Django’s Custom User Model |
| **Version Control** | Git / GitHub |
| **IDE** | VS Code |

---

## 📂 Project Structure

D:\rolebased_app
│
├── manage.py
│
├── rolebased_app
│ ├── settings.py
│ ├── urls.py
│ └── ...
│
├── user_accounts
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── forms.py
│ ├── decorators.py
│ └── templates\accounts
│ ├── base.html
│ ├── home.html
│ ├── dashboard.html
│ ├── profile.html
│ ├── user_list.html
│ └── ...
│
└── static
├── css\style.css
├── js\main.js
└── images\


---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/rolebased_app.git
   cd rolebased_app


Create a virtual environment

python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux


Install dependencies

pip install django


Run migrations

python manage.py makemigrations
python manage.py migrate


Create a superuser (optional)

python manage.py createsuperuser


Run the server

python manage.py runserver


Access the app

http://127.0.0.1:8000/

🧪 Demo Roles
Role	Access	Description
Admin	✅ Full	Can manage users (CRUD), view dashboard stats
Manager	⚙️ Partial	Can view dashboard, limited access
Normal User	👤 Limited	Can only view & edit own profile
🧾 Output Preview

Dashboard:

Displays total users, Admin/Manager/User count

Recent user list (latest 5)

Profile:

Shows current user info

“Edit Profile” form with live updates

Manage Users (Admin Only):

Table with username, email, role, active status, joined date

Buttons: ✏️ Edit / 🗑️ Delete / ➕ Create User

🛡️ Security

Passwords hashed using Django’s built-in PBKDF2

CSRF and session protection enabled

Server-side role verification via decorators

🎯 Learning Outcomes

Implemented custom user model

Mastered role-based authorization

Integrated Bootstrap UI with Django templates

Created CRUD operations and dynamic dashboards

🧠 Future Enhancements

Email verification and password reset

JWT-based authentication for APIs

Pagination and user activity logs

RESTful API version using Django REST Framework (DRF)

📜 License

This project is open-source and available under the MIT License.

👨‍💻 Author

Koppula Madava Reddy
📧 koppulamadavareddy@example.com

💼 LinkedIn Profile

💻 GitHub

🏁 Summary

A complete Role-Based User Management System demonstrating real-world full-stack development using Django. Includes authentication, authorization, admin dashboard, CRUD operations, and a polished Bootstrap-based UI — perfect for showcasing practical skills to recruiters and interviewers.


---

Would you like me to **add Markdown badges and visuals (tech icons, GIF demo placeholders)** to make it look like a real **GitHub professional README** (like those seen on trending repos)?  
It’ll make your repo visually stand out.

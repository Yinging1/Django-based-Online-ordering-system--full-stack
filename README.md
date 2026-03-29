TableTap is a Django-based full-stack web application that enables users to scan dynamic QR codes to access restaurant menus and place orders online. The system supports multiple roles including administrators, restaurant managers, and staff, with full backend management capabilities.
Features
QR code-based ordering system
Role-based access control (Admin, Manager, Staff)
Menu and restaurant management
Order creation and tracking
Dynamic menu display per restaurant and table
Tech Stack
Backend: Python, Django
Frontend: HTML, CSS, JavaScript
Database: SQLite (default Django DB)

git clone <your-repo-link>
cd tabletap
python -m venv venv
Windos：venv\Scripts\activate
pip install django
python manage.py createsuperuser
python manage.py runserver

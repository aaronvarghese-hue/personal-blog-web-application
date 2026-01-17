Personal Blog Web Application (Django)

Project Description
This is a Personal Blog Web Application developed using Django as part of my final project
for the Entri Python with Django course. The main aim of this project is to build a real,
usable blog website that follows proper Django project structure and concepts.

In this application, blog posts are managed using the Django Admin Panel. Users can view
blog posts, search for content, filter posts by category, and like posts. Authentication
is implemented to handle login and logout functionality.

This project demonstrates my understanding of Django fundamentals such as models, views,
templates, URL routing, authentication, CRUD operations, and project organization.


Features
- User authentication (Login and Logout)
- Django Admin Panel for managing blog posts
- Create, update, and delete blog posts (CRUD)
- Blog post listing and detailed view
- Image upload support for blog posts
- Like system for blog posts
- Search functionality
- Category-based filtering
- Clean and responsive user interface
- Proper project structure following Django standards


Tech Stack
Backend  : Python, Django
Frontend : HTML, CSS
Database : SQLite (for development)
Tools    : Git, GitHub


Project Structure
Personal Blog Web Application/
├── blog/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── apps.py
├── blogproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── media/
│   ├── posts/
│   └── .gitkeep
├── screenshots/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.txt


How to Run the Project Locally
1. Clone the GitHub repository
2. Navigate to the project directory
3. Create a virtual environment:
   python -m venv venv

4. Activate the virtual environment:
   Windows:
   venv\Scripts\activate

   macOS/Linux:
   source venv/bin/activate

5. Install required dependencies:
   pip install -r requirements.txt

6. Apply database migrations:
   python manage.py migrate

7. Create a superuser for admin access:
   python manage.py createsuperuser

8. Run the development server:
   python manage.py runserver

9. Open the browser and go to:
   http://127.0.0.1:8000/

Admin Panel:
http://127.0.0.1:8000/admin/


Admin Usage
The Django Admin Panel is used to manage blog posts.
- Admin can add new posts with title, content, image, and category
- Admin can edit or delete existing posts
- This approach is suitable for a personal blog where the owner controls content


Notes
- The SQLite database file is not included in the repository and will be generated after
  running migrations.
- Uploaded media files are ignored in GitHub. The media folder is kept using .gitkeep.
- This project is created for academic and learning purposes.


Course Information
This project was developed as part of a 7-month Python Programming with Django course
conducted by Entri.


Screenshots

Admin Dashboard
![Admin Dashboard](screenshots/Admin_dashboard.png)

Home Page
![Home Page](screenshots/Home_page.png)

Blog Post Detail
![Post Detail](screenshots/Post_details.png)


Author
Aaron Varghese
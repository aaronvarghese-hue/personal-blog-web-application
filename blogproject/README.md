Personal Blog Web Application (Django)

This is a Personal Blog Web Application developed using Django as part 
of my final project for the ENTRI Python Programming with Django course. 
The main aim of this project is to build a real, usable blog website that 
follows proper Django project structure and concepts.

Project Overview This project is a fully functional Personal Blog Web
Application developed using Django. It was built as a complete
end‑to‑end web application demonstrating both frontend and backend
development skills. The application includes user authentication, full
CRUD functionality, a like system, a comment system, profile management,
and Django admin integration.

The goal of this project was to build a real-world, production-style
blog platform that follows proper Django architecture and best
practices.

This application demonstrates strong understanding of: - Django Models
and Database Relationships - Authentication & Authorization - CRUD
Operations - Template Rendering - URL Routing - Static & Media File
Handling - AJAX (Like System) - Clean UI/UX Design - Project Structuring
and Organization

Core Features

User Authentication System - User Registration (Sign Up) - Login &
Logout - Authentication-based access control - Protected routes for
editing and deleting content

Blog Post Management (Full CRUD) - Create new blog posts - Edit existing
posts - Delete posts with confirmation dialog - Upload featured images -
Category selection for posts - View all posts on homepage - Detailed
post view page

Comments System - Add comments to posts - Edit comments (only by comment
author) - Delete comments with confirmation - Display comment author and
timestamp - Professionally styled comment cards

Like System - Like and Unlike posts - Dynamic like count update -
Authentication required to like - Clean button styling and interaction
feedback

User Profile Page - Profile avatar generated from username initial -
Display user email - Member since date - Total posts count - List of
user’s posts - Edit and delete options for own posts

Search & Filtering - Search posts by keyword - Filter posts by
category - Clean empty-state handling

Admin Panel Integration - Manage posts, comments, users, and
categories - Secure admin login - Content moderation capability

Technical Stack

Backend: - Python - Django

Frontend: - HTML5 - CSS3

Database: - SQLite (Development)

Tools & Workflow: - Git - GitHub - Virtual Environment - Django Admin

How to Run the Project Locally

1.  Clone the repository: git clone

2.  Navigate into the project directory: cd project-folder

3.  Create a virtual environment: python -m venv venv

4.  Activate the virtual environment: Windows: venv

    macOS/Linux: source venv/bin/activate

5.  Install dependencies: pip install -r requirements.txt

6.  Apply migrations: python manage.py migrate

7.  Create a superuser (for admin access): python manage.py
    createsuperuser

8.  Run the development server: python manage.py runserver

9.  Open your browser and visit: http://127.0.0.1:8000/

Admin Panel: http://127.0.0.1:8000/admin/

Screenshots

This project includes 26 detailed screenshots demonstrating:

-   Sign Up Page
-   Login Page
-   Home Page (Before & After Login)
-   Post Details Page
-   Comment Section
-   Like Functionality
-   Add / Edit / Delete Comment
-   Create Post
-   Edit Post
-   Delete Post Confirmation
-   User Profile Page
-   Empty State Handling
-   Admin Login & Dashboard

Security & Best Practices

-   Only authors can edit or delete their own posts
-   Only comment authors can edit or delete their comments
-   CSRF protection enabled
-   Media files excluded from version control
-   Database file excluded from repository

Project Purpose

This project was built as part of my final project for the ENTRI Python 
Programming with Django course and it is also a practical demonstration 
of my full-stack Django development skills. It reflects my ability to 
design, implement, and structure a real web application following 
industry-style development practices.

Author

Aaron Varghese
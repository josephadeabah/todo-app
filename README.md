# FastAPI To-Do App

## Overview

This is a simple **To-Do Web Application** built with **FastAPI, SQLite, SQLAlchemy, and Jinja2 templates**.
The application allows users to create, edit, complete, and delete tasks through a web interface.

This project was built as part of a Python backend learning journey and demonstrates full CRUD operations with a database and web interface.

---

## Features

* Add new tasks
* View all tasks
* Mark tasks as complete
* Edit tasks
* Delete tasks
* Data stored in SQLite database
* Simple responsive UI
* FastAPI backend
* SQLAlchemy ORM
* Jinja2 Templates

---

## Tech Stack

* Python
* FastAPI
* SQLite
* SQLAlchemy
* Jinja2
* Uvicorn
* HTML/CSS

---

## Project Structure

```
todo-app/
│
├── app.py
├── models.py
├── database.py
├── requirements.txt
├── todo.db
│
├── templates/
│   ├── index.html
│   └── edit.html
│
└── README.md
```

---

## Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/todo-app.git
cd todo-app
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate virtual environment

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run the application

```
python -m uvicorn app:app --reload
```

### 6. Open in browser

```
http://127.0.0.1:8000
```

---

## API Routes

| Method | Route          | Description        |
| ------ | -------------- | ------------------ |
| GET    | /              | View all tasks     |
| POST   | /add           | Add new task       |
| GET    | /complete/{id} | Mark task complete |
| GET    | /edit/{id}     | Edit task page     |
| POST   | /edit/{id}     | Save edited task   |
| GET    | /delete/{id}   | Delete task        |

---

## Learning Objectives From This Project

This project covers:

* FastAPI basics
* Routing
* HTML Forms
* Jinja2 Templates
* SQLite database
* SQLAlchemy ORM
* CRUD operations
* Dependency Injection
* Virtual environments
* Git & GitHub workflow

---

## Future Improvements

* User authentication (login/register)
* Task due dates
* Task categories
* REST API version
* React frontend
* Deployment (Render/Railway)
* Docker support

---

## Author

Built by **Joseph Adeabah** as part of a Python backend development learning journey.

---

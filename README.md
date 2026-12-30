# Simple MySQL and FastAPI Project

A beginner-friendly Python backend project that connects **FastAPI with a MySQL database** using SQLAlchemy ORM. It allows users to insert student details through HTTP requests and retrieve the stored records.

## 🚀 Technologies Used

- **Python** – Backend programming language.
- **FastAPI** – Building REST APIs.
- **MySQL** – Relational database for storing student information.
- **SQLAlchemy** – ORM for database operations.
- **PyMySQL** – MySQL database driver.
- **Uvicorn** – ASGI server to run the FastAPI application.
- **Python-dotenv** – Loading database credentials from a `.env` file.

## 📁 Project Structure

```text
simple-mysql-and-fastapi-project/
│
├── database.py        # Database connection and session setup
├── main.py            # FastAPI application and API endpoints
├── models.py          # Student database model
├── requirements.txt   # Project dependencies
├── .env               # Database credentials
└── .gitignore         # Files excluded from Git
```

## ✨ Features

- Connect FastAPI to MySQL.
- Automatically create the students table using SQLAlchemy.
- Insert student details into the database.
- Retrieve all student records.
- Manage database sessions using FastAPI dependency injection.
- Keep database credentials in environment variables.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ijazahammadsk-sketch/simple-mysql-and-fastapi-project.git
```

### 2. Navigate to the project directory

```bash
cd simple-mysql-and-fastapi-project
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE mysqldb;
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
DB_PASSWORD=your_mysql_password
```

Update the database username, host, port and database name in `database.py` if your MySQL configuration is different.

**Note:** Never upload your `.env` file to GitHub.

### 7. Run the application

```bash
uvicorn main:app --reload
```

The application will run at:

`http://127.0.0.1:8000`

## 🔗 API Endpoints

### 1. Insert Student Details

- **Method:** POST
- **Endpoint:** `/students`

Example request:

```http
POST http://127.0.0.1:8000/students?name=Ijaz&age=23&email=ijaz@example.com
```

This endpoint accepts student details, inserts them into the MySQL database and returns the created student record.

### 2. Retrieve Student Details

- **Method:** GET
- **Endpoint:** `/students`

Example:

```http
GET http://127.0.0.1:8000/students
```

Returns all student records stored in the database.

## 📖 API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

`http://127.0.0.1:8000/docs`

You can test the POST and GET endpoints directly from your browser.

## 🔄 How the Project Works

1. The user sends student details through an HTTP POST request.
2. FastAPI receives the request.
3. SQLAlchemy ORM creates a Student object.
4. The database session adds and commits the student record.
5. MySQL stores the student information.
6. A GET request retrieves the stored student records.
7. FastAPI returns the data as a JSON response.

## 🎯 Learning Outcomes

Through this project, I learned:

- How to build REST APIs using FastAPI.
- How to connect Python applications with MySQL.
- How SQLAlchemy ORM works.
- How to perform database insert and retrieve operations.
- How to manage database sessions using `Depends()`.
- How to use environment variables to protect database credentials.
- How to run FastAPI applications using Uvicorn.

## 👨‍💻 Author

**Shaik Ijaz Ahammad**

GitHub: https://github.com/ijazahammadsk-sketch

AI-Powered Text-to-SQL Assistant

An AI-powered backend application that converts natural-language questions into SQL queries using Google Gemini and retrieves results from a PostgreSQL database.

Project Overview

This project allows users to ask questions in simple English instead of manually writing SQL queries.

For example:

Input:

«Show employees earning more than 40000.»

Generated SQL:

SELECT name, amount
FROM employees
JOIN salaries ON employees.id = salaries.employee_id
WHERE amount > 40000;

The generated SQL is validated before execution, and the results are returned through a FastAPI endpoint.

Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Google Gemini API
- SQLGlot
- Pydantic
- Uvicorn
- python-dotenv

Key Features

- Converts natural-language questions into SQL queries.
- Uses Google Gemini to generate SQL.
- Connects to PostgreSQL using SQLAlchemy.
- Validates SQL queries using SQLGlot.
- Uses a read-only database account for query execution.
- Includes query execution timeout and result row limit.
- Provides REST API endpoints through FastAPI.

Database Structure

The project uses three main tables:

- departments: Stores department information.
- employees: Stores employee information.
- salaries: Stores employee salary information.

Relationships:

- One department can have multiple employees.
- One employee can have multiple salary records.

Project Structure

text-to-sql-assistant/
│
├── main.py
├── database.py
├── models.py
├── create_tables.py
├── seed_data.py
├── query_service.py
├── schemas.py
├── ai_services.py
├── test_ai.py
├── requirements.txt
├── .env
└── .gitignore

API Endpoints

Method| Endpoint| Purpose
GET| "/"| Root endpoint
GET| "/health"| Application health check
GET| "/db-health"| Database health check
POST| "/ask"| Convert a question into SQL and retrieve results
POST| "/execute-query"| Validate and execute a supplied SQL query

Interactive API documentation is available through:

"http://127.0.0.1:8000/docs"

Installation and Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

pip install -r requirements.txt

4. Create a ".env" file with your own configuration:

GEMINI_API_KEY=your_gemini_api_key
DATABASE_URL=your_postgresql_database_url
READONLY_DATABASE_URL=your_readonly_database_url

5. Create the database tables and insert sample data:

python create_tables.py
python seed_data.py

6. Start the FastAPI server:

uvicorn main:app --reload

7. Open the API documentation:

"http://127.0.0.1:8000/docs"

Security and Limitations

- SQLGlot is used to validate generated SQL.
- Query execution uses a PostgreSQL read-only account.
- Query execution has a configured timeout and result limit.
- The current implementation focuses on supported read-only SQL queries. Not every SQL feature has been verified.

Future Improvements

- Support additional SQL query patterns.
- Improve SQL validation and error handling.
- Add query history.
- Improve response formatting.

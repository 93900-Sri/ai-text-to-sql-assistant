import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api_key)

def generate_sql(question:str):
    response=client.models.generate_content(model="gemini-3.5-flash-lite",contents=f"""
    convert the following natural language question into SQL.
    Database tables:
    departments:
    - id
    - name
    employees:
    - id
    - name
    - department_id
    salaries:
    - id
    - employee_id
    - amount
    - payment_date

    User question:{question}

    Rules:
    1.Use JOIN when multiple tables are needed.
    2.Always use unique column aliases.
    3.Use employees.name AS employee_name.
    4.Use salaries.amount AS salary_amount.
    5.Use departments.name AS department_name.
    6.Generate only SELECT queries.

    Return only the raw SQL query.No explanation and no markdown formatting."""
        )
    sql=response.text.strip()
    sql=sql.removeprefix("'''sql").removeprefix("'''").removesuffix("'''").strip()
    return sql
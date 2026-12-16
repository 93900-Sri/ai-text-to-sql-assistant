from ai_services import generate_sql
from query_service import validate_sql

# question="Show all employees earning more than 40000 along with their department names"

# sql_query=generate_sql(question)

# print("Generated SQL:")

# print(sql_query)

# print("validation result:",validate_sql(sql_query))

test_queries=["SELECT * FROM employees",
              "SELECT name FROM employees WHERE id=1",
              "DELETE FROM employees",
              "WITH high_salary AS (SELECT * FROM salaries WHERE amount> 40000) SELECT * FROM high_salary"
              "UPDATE employees SET name='Test'",
              "SELECT * FROM employees;DROP TABLE employees",
              "DROP TABLE employees"]
for query in test_queries:
    print("Query:",query)
    print("Valid:",validate_sql(query))
    print("-"*40)
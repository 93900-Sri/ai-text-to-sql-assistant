import re
import sqlglot
from sqlglot import exp
from sqlalchemy import text
from database import readonly_engine

def validate_sql(query:str):

    try:
        statements=sqlglot.parse(query,read="postgres")

        if len(statements)!=1 or statements[0] is None:
            return False
        statement=statements[0]

        if not isinstance(statement,exp.Query):
            return False

        forbidden=(exp.Insert,
                   exp.Update,
                   exp.Delete,
                   exp.Drop,
                   exp.Create,
                   exp.Alter,
                   exp.Merge,)
        for node in forbidden:
                if statement.find(node):
                    return False
        if statement.find(exp.Into):
                return False

        return True
    except Exception:
        return False

def execute_sql_query(sql_query:str):
    if not validate_sql(sql_query):
        return{"error":"Unsafe or unsupported SQL query"}

    try:
        with readonly_engine.connect() as connection:
            connection.execute(text("SET LOCAL statement_timeout='5s'"))
            result=connection.execute(text(sql_query))

            rows=result.mappings().fetchmany(100)

            return [dict(row) for row in rows]
    except Exception as e:
        print("Validation error:",repr(e))
        return {"error":str(e)}


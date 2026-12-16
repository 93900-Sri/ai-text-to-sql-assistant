from ai_services import generate_sql
from pydantic import BaseModel
from query_service import execute_sql_query

from fastapi import FastAPI
from sqlalchemy import text
from database import engine

from fastapi import HTTPException
from schemas import QueryRequest,AskRequest
 

app=FastAPI(title="Ai-Powered Text-to-sql Ass",
            description="Convert speech to code ")

class QueryRequest(BaseModel):
    query:str

@app.post("/execute-query")
def execute_query(request:QueryRequest):
    result=execute_sql_query(request.query)
    return {"results":result}

@app.get("/")
def home():
    return {"mes":"Welcome to Ai powered "}

@app.get("/health")
def health_check():
    return {"status":"healthy"}

@app.get("/db-health")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            return {"Database":"connected"}
    except Exception as e:
        return{
            "Database":"disconnected",
            "error":str(e)
        }

class QuestionRequest(BaseModel):
    question:str

# @app.post("/ask")
# def ask_database(request:QueryRequest):
#     sql_query=generate_sql(request.query)
#     result=execute_sql_query(sql_query)

#     return{
#         "question":request.query,
#         "generated_sql":sql_query,
#         "results":result
#     }

@app.post("/ask")
def ask_question(request:AskRequest):

    sql_query=generate_sql(request.question)
    print(repr(sql_query))
    result=execute_sql_query(sql_query)

    if isinstance(result,dict) and "error" in result:
        raise HTTPException(status_code=400,detail=result["error"])

    return { "question":request.question,"generated_sql":sql_query,"data":result}

@app.post("/execute-query")
def execute_query(request:QueryRequest):
    result=execute_sql_query(request.sql_query)
 
    if isinstance(result,dict) and "error" in result:
        raise HTTPException(status_code=400,detail=result["error"])
    return {
        "success":True,
        "data":result
    }
                             

from pydantic import BaseModel,Field

class QueryRequest(BaseModel):
    sql_query:str=Field(...,
                        min_length=6,
                        description="SQL query generated from the user's question")

class AskRequest(BaseModel):
    question:str = Field(...,min_length=3)
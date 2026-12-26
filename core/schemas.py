from pydantic import BaseModel, Field

class Auth(BaseModel):
    email: str = Field(min_length=3, max_length=254)
    password: str = Field(min_length=12, max_length=128)

class Case(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    problem: str = Field(min_length=5, max_length=12000)
    state: str = Field(max_length=100)
    date: str = Field(max_length=100)
    reviewed_document: str = Field(default='', max_length=16000)

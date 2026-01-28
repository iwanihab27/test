from fastapi import FastAPI
from sqlalchemy.orm import Session
from db import SessionLocal
from models import Knowledge
from knowledge import built_in_answers, slang_map


app = FastAPI()



def normalize_input(user_input: str) -> str:
    return slang_map.get(user_input.lower(), user_input.lower())

def get_answer_from_builtin(user_input: str) -> str:
    normalized = normalize_input(user_input)
    return built_in_answers.get(normalized, None)

def get_answer_from_db(user_input: str) -> str:
    normalized = normalize_input(user_input)
    db: Session = SessionLocal()
    answer_row = db.query(Knowledge).filter(Knowledge.content.ilike(f"%{normalized}%")).first()
    db.close()
    return answer_row.content if answer_row else None

def get_answer(user_input: str) -> str:
    answer = get_answer_from_builtin(user_input)
    if answer:
        return answer

    answer = get_answer_from_db(user_input)

    if answer:
        return answer
    return "Sorry, I don't know the answer to that yet."



@app.get("/")
def read_root():
    return {"message": "Welcome to RAG-Bot API!"}

@app.get("/ask")
def ask_question(q: str):
    answer = get_answer(q)
    return {"question": q, "answer": answer}

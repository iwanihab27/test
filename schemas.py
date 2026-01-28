from pydantic import BaseModel


class Question(BaseModel):
    question: str

class Answer(BaseModel):
    context_used: str
    prompt_sent_to_ai: str

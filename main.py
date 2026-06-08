from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine
import models
from pydantic import BaseModel
from typing import Optional

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="NovaLearn API")

class QuestionCreate(BaseModel):
    class_name: str
    subject: str
    chapter: str
    question_text: str
    answer_text: str
    explanation: Optional[str] = None
    difficulty: Optional[str] = "medium"

@app.get("/")
def root():
    return {"message": "NovaLearn API is running"}

@app.post("/questions/")
def create_question(question: QuestionCreate, db: Session = Depends(get_db)):
    db_question = models.Question(**question.dict())
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question

@app.get("/questions/")
def get_questions(subject: Optional[str] = None, class_name: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(models.Question)
    if subject:
        query = query.filter(models.Question.subject == subject)
    if class_name:
        query = query.filter(models.Question.class_name == class_name)
    return query.all()
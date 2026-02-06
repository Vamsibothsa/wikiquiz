from sqlalchemy.orm import Session
from .models import WikiQuiz

def get_quiz_by_url(db: Session, url: str):
    return db.query(WikiQuiz).filter(WikiQuiz.url == url).first()

def save_quiz(db: Session, quiz: WikiQuiz):
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return quiz

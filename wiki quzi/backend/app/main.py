from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Base, WikiQuiz
from .scraper import scrape_wikipedia
from .llm import generate_quiz, generate_related_topics
from .crud import get_quiz_by_url, save_quiz

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Wikipedia Quiz Generator")


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/generate")
def generate_quiz_from_url(url: str, db: Session = Depends(get_db)):

    # Clean URL
    url = url.strip()

    # Proper Wikipedia URL validation
    if "wikipedia.org/wiki/" not in url:
        raise HTTPException(
            status_code=400,
            detail="Please provide a valid Wikipedia article URL"
        )

    # Check cache
    existing = get_quiz_by_url(db, url)
    if existing:
        return existing.data

    # Scrape Wikipedia safely
    try:
        scraped = scrape_wikipedia(url)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to scrape Wikipedia page: {str(e)}"
        )

    # Generate using LLM
    try:
        quiz = generate_quiz(scraped["summary"])
        related_topics = generate_related_topics(scraped["summary"])
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"LLM generation failed: {str(e)}"
        )

    data = {
        "url": url,
        "title": scraped["title"],
        "summary": scraped["summary"],
        "sections": scraped["sections"],
        "quiz": quiz,
        "related_topics": related_topics
    }

    #  Save to DB
    record = WikiQuiz(
        url=url,
        title=scraped["title"],
        summary=scraped["summary"],
        data=data,
        raw_html=scraped["raw_html"]
    )

    save_quiz(db, record)
    return data


@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(WikiQuiz).all()


@app.get("/history/{quiz_id}")
def get_quiz_details(quiz_id: int, db: Session = Depends(get_db)):
    quiz = db.query(WikiQuiz).filter(WikiQuiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz.data

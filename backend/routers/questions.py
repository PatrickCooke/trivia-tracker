"""
Trivia Question Tracker - Questions Router
API endpoints for managing trivia questions
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import crud
import schemas
from database import get_session

router = APIRouter()


def get_db():
    """Dependency to get database session"""
    db = get_session()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=schemas.QuestionListResponse)
def list_questions(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    category: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get a list of questions with optional filtering
    
    - **skip**: Number of records to skip (pagination)
    - **limit**: Maximum number of records to return
    - **category**: Filter by category (e.g., "History", "Science")
    - **search**: Search in question text or answer
    """
    questions = crud.get_questions(db, skip=skip, limit=limit, category=category, search=search)
    total = crud.get_questions_count(db, category=category, search=search)
    
    return {
        "questions": questions,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit
    }


@router.get("/categories", response_model=List[str])
def list_categories(db: Session = Depends(get_db)):
    """Get all unique question categories"""
    categories = crud.get_categories(db)
    return [cat[0] for cat in categories]


@router.get("/{question_id}", response_model=schemas.Question)
def get_question(question_id: int, db: Session = Depends(get_db)):
    """Get a specific question by ID"""
    question = crud.get_question(db, question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    return question


@router.post("/", response_model=schemas.Question, status_code=201)
def create_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    """Create a new question"""
    return crud.create_question(db, question)


@router.put("/{question_id}", response_model=schemas.Question)
def update_question(
    question_id: int,
    question: schemas.QuestionUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing question"""
    db_question = crud.update_question(db, question_id, question)
    if not db_question:
        raise HTTPException(status_code=404, detail="Question not found")
    return db_question


@router.delete("/{question_id}", response_model=schemas.Question)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    """Delete a question"""
    db_question = crud.delete_question(db, question_id)
    if not db_question:
        raise HTTPException(status_code=404, detail="Question not found")
    return db_question


@router.get("/{question_id}/usage")
def get_question_usage(question_id: int, db: Session = Depends(get_db)):
    """
    Get usage statistics for a question
    Shows which events used this question and when
    """
    question = crud.get_question(db, question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    usage = crud.get_question_usage(db, question_id)
    return usage
"""
Trivia Question Tracker - Events Router
API endpoints for managing trivia events
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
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


@router.get("/", response_model=List[schemas.TriviaEvent])
def list_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get a list of all trivia events, ordered by date (most recent first)"""
    return crud.get_events(db, skip=skip, limit=limit)


@router.get("/{event_id}", response_model=schemas.TriviaEvent)
def get_event(event_id: int, db: Session = Depends(get_db)):
    """Get a specific event by ID"""
    event = crud.get_event(db, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


@router.post("/", response_model=schemas.TriviaEvent, status_code=201)
def create_event(event: schemas.TriviaEventCreate, db: Session = Depends(get_db)):
    """Create a new trivia event"""
    return crud.create_event(db, event)


@router.put("/{event_id}", response_model=schemas.TriviaEvent)
def update_event(
    event_id: int,
    event: schemas.TriviaEventUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing event"""
    db_event = crud.update_event(db, event_id, event)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event


@router.delete("/{event_id}", response_model=schemas.TriviaEvent)
def delete_event(event_id: int, db: Session = Depends(get_db)):
    """Delete an event (cascades to teams and answers)"""
    db_event = crud.delete_event(db, event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event


@router.get("/{event_id}/questions", response_model=List[schemas.EventQuestionDetail])
def get_event_questions(event_id: int, db: Session = Depends(get_db)):
    """Get all questions for an event, organized by round and order"""
    event = crud.get_event(db, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    event_questions = crud.get_event_questions(db, event_id)
    
    # Attach full question details
    result = []
    for eq in event_questions:
        question = crud.get_question(db, eq.question_id)
        result.append({
            "id": eq.id,
            "event_id": eq.event_id,
            "question_id": eq.question_id,
            "round_number": eq.round_number,
            "question_order": eq.question_order,
            "question": question
        })
    
    return result


@router.post("/{event_id}/questions", response_model=schemas.EventQuestion, status_code=201)
def add_question_to_event(
    event_id: int,
    event_question: schemas.EventQuestionCreate,
    db: Session = Depends(get_db)
):
    """Add a question to an event"""
    # Verify event exists
    event = crud.get_event(db, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    # Verify question exists
    question = crud.get_question(db, event_question.question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Ensure event_id matches
    if event_question.event_id != event_id:
        raise HTTPException(status_code=400, detail="Event ID mismatch")
    
    return crud.create_event_question(db, event_question)


@router.delete("/questions/{event_question_id}")
def remove_question_from_event(event_question_id: int, db: Session = Depends(get_db)):
    """Remove a question from an event"""
    db_eq = crud.delete_event_question(db, event_question_id)
    if not db_eq:
        raise HTTPException(status_code=404, detail="Event question not found")
    return {"message": "Question removed from event"}
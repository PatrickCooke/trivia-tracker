"""
Trivia Question Tracker - Teams Router
API endpoints for managing teams and their answers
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


@router.get("/", response_model=List[schemas.Team])
def list_teams(
    event_id: Optional[int] = Query(None, description="Filter by event ID"),
    db: Session = Depends(get_db)
):
    """
    Get teams, optionally filtered by event
    
    - **event_id**: If provided, only returns teams for that event
    """
    if event_id is not None:
        return crud.get_teams_by_event(db, event_id)
    else:
        # If no event_id, return all teams (you might want to add this to crud.py)
        raise HTTPException(status_code=400, detail="event_id parameter is required")


@router.get("/{team_id}", response_model=schemas.Team)
def get_team(team_id: int, db: Session = Depends(get_db)):
    """Get a specific team by ID"""
    team = crud.get_team(db, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team


@router.post("/", response_model=schemas.Team, status_code=201)
def create_team(team: schemas.TeamCreate, db: Session = Depends(get_db)):
    """Create a new team for an event"""
    # Verify event exists
    event = crud.get_event(db, team.event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    return crud.create_team(db, team)


@router.put("/{team_id}", response_model=schemas.Team)
def update_team(
    team_id: int,
    team: schemas.TeamUpdate,
    db: Session = Depends(get_db)
):
    """Update a team (name, final score, final rank)"""
    db_team = crud.update_team(db, team_id, team)
    if not db_team:
        raise HTTPException(status_code=404, detail="Team not found")
    return db_team


@router.delete("/{team_id}", response_model=schemas.Team)
def delete_team(team_id: int, db: Session = Depends(get_db)):
    """Delete a team (cascades to answers)"""
    db_team = crud.delete_team(db, team_id)
    if not db_team:
        raise HTTPException(status_code=404, detail="Team not found")
    return db_team


@router.get("/{team_id}/answers", response_model=List[schemas.TeamAnswer])
def get_team_answers(team_id: int, db: Session = Depends(get_db)):
    """Get all answers for a team"""
    team = crud.get_team(db, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    return crud.get_team_answers(db, team_id)


@router.post("/{team_id}/answers", response_model=schemas.TeamAnswer, status_code=201)
def record_team_answer(
    team_id: int,
    answer: schemas.TeamAnswerCreate,
    db: Session = Depends(get_db)
):
    """Record a team's answer to a question"""
    # Verify team exists
    team = crud.get_team(db, team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # Verify answer's team_id matches
    if answer.team_id != team_id:
        raise HTTPException(status_code=400, detail="Team ID mismatch")
    
    # Verify question exists
    question = crud.get_question(db, answer.question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Verify event exists
    event = crud.get_event(db, answer.event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    return crud.create_team_answer(db, answer)


@router.put("/answers/{answer_id}", response_model=schemas.TeamAnswer)
def update_team_answer(
    answer_id: int,
    answer: schemas.TeamAnswerUpdate,
    db: Session = Depends(get_db)
):
    """Update a team's answer (for grading/corrections)"""
    db_answer = crud.update_team_answer(db, answer_id, answer)
    if not db_answer:
        raise HTTPException(status_code=404, detail="Answer not found")
    return db_answer
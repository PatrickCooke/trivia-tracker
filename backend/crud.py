"""
Trivia Question Tracker - CRUD Operations
Database operations for all models
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional
from datetime import date
import models
import schemas


# ========== HOST CRUD ==========

def get_host(db: Session, host_id: int):
    host = db.query(models.Host).filter(models.Host.id == host_id).first()
    if host:
        # Calculate events_hosted from actual events
        host.events_hosted = db.query(func.count(models.TriviaEvent.id)).filter(
            models.TriviaEvent.host_id == host_id
        ).scalar() or 0
    return host


def get_hosts(db: Session, skip: int = 0, limit: int = 100):
    hosts = db.query(models.Host).offset(skip).limit(limit).all()
    # Calculate events_hosted for each host
    for host in hosts:
        host.events_hosted = db.query(func.count(models.TriviaEvent.id)).filter(
            models.TriviaEvent.host_id == host.id
        ).scalar() or 0
    return hosts


def create_host(db: Session, host: schemas.HostCreate):
    db_host = models.Host(
        name=host.name,
        email=host.email,
        date_onboarded=date.today(),
        notes=host.notes
    )
    db.add(db_host)
    db.commit()
    db.refresh(db_host)
    return db_host


def update_host(db: Session, host_id: int, host: schemas.HostUpdate):
    db_host = get_host(db, host_id)
    if db_host:
        update_data = host.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_host, key, value)
        db.commit()
        db.refresh(db_host)
    return db_host


def delete_host(db: Session, host_id: int):
    db_host = get_host(db, host_id)
    if db_host:
        db.delete(db_host)
        db.commit()
    return db_host


# ========== QUESTION CRUD ==========

def get_question(db: Session, question_id: int):
    return db.query(models.Question).filter(models.Question.id == question_id).first()


def get_questions(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    category: Optional[str] = None,
    search: Optional[str] = None
):
    query = db.query(models.Question)
    
    if category:
        query = query.filter(models.Question.category == category)
    
    if search:
        query = query.filter(
            models.Question.question_text.contains(search) |
            models.Question.correct_answer.contains(search)
        )
    
    return query.offset(skip).limit(limit).all()


def get_questions_count(
    db: Session,
    category: Optional[str] = None,
    search: Optional[str] = None
):
    query = db.query(func.count(models.Question.id))
    
    if category:
        query = query.filter(models.Question.category == category)
    
    if search:
        query = query.filter(
            models.Question.question_text.contains(search) |
            models.Question.correct_answer.contains(search)
        )
    
    return query.scalar()


def get_categories(db: Session):
    """Get all unique categories"""
    return db.query(models.Question.category).distinct().all()


def create_question(db: Session, question: schemas.QuestionCreate):
    db_question = models.Question(
        question_text=question.question_text,
        correct_answer=question.correct_answer,
        category=question.category,
        points_possible=question.points_possible,
        date_created=date.today(),
        created_by_host_id=question.created_by_host_id,
        is_multi_part=question.is_multi_part,
        multi_part_details=question.multi_part_details,
        notes=question.notes
    )
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question


def update_question(db: Session, question_id: int, question: schemas.QuestionUpdate):
    db_question = get_question(db, question_id)
    if db_question:
        update_data = question.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_question, key, value)
        db.commit()
        db.refresh(db_question)
    return db_question


def delete_question(db: Session, question_id: int):
    db_question = get_question(db, question_id)
    if db_question:
        db.delete(db_question)
        db.commit()
    return db_question


def get_question_usage(db: Session, question_id: int):
    """Get usage statistics for a question"""
    events = db.query(models.EventQuestion).filter(
        models.EventQuestion.question_id == question_id
    ).join(models.TriviaEvent).all()
    
    return {
        "times_used": len(events),
        "events": [
            {
                "event_id": eq.event_id,
                "event_name": eq.event.event_name,
                "event_date": eq.event.event_date,
                "round_number": eq.round_number,
                "question_order": eq.question_order
            }
            for eq in events
        ]
    }


# ========== EVENT CRUD ==========

def get_event(db: Session, event_id: int):
    return db.query(models.TriviaEvent).filter(models.TriviaEvent.id == event_id).first()


def get_events(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.TriviaEvent).order_by(desc(models.TriviaEvent.event_date)).offset(skip).limit(limit).all()


def create_event(db: Session, event: schemas.TriviaEventCreate):
    db_event = models.TriviaEvent(
        event_name=event.event_name,
        event_date=event.event_date,
        location=event.location,
        num_teams=event.num_teams,
        host_id=event.host_id,
        total_rounds=event.total_rounds,
        notes=event.notes
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event


def update_event(db: Session, event_id: int, event: schemas.TriviaEventUpdate):
    db_event = get_event(db, event_id)
    if db_event:
        update_data = event.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_event, key, value)
        db.commit()
        db.refresh(db_event)
    return db_event


def delete_event(db: Session, event_id: int):
    db_event = get_event(db, event_id)
    if db_event:
        db.delete(db_event)
        db.commit()
    return db_event


# ========== TEAM CRUD ==========

def get_team(db: Session, team_id: int):
    return db.query(models.Team).filter(models.Team.id == team_id).first()


def get_teams_by_event(db: Session, event_id: int):
    return db.query(models.Team).filter(models.Team.event_id == event_id).all()


def create_team(db: Session, team: schemas.TeamCreate):
    db_team = models.Team(
        team_name=team.team_name,
        event_id=team.event_id
    )
    db.add(db_team)
    db.commit()
    db.refresh(db_team)
    return db_team


def update_team(db: Session, team_id: int, team: schemas.TeamUpdate):
    db_team = get_team(db, team_id)
    if db_team:
        update_data = team.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_team, key, value)
        db.commit()
        db.refresh(db_team)
    return db_team


def delete_team(db: Session, team_id: int):
    db_team = get_team(db, team_id)
    if db_team:
        db.delete(db_team)
        db.commit()
    return db_team


# ========== EVENT QUESTION CRUD ==========

def get_event_questions(db: Session, event_id: int):
    return db.query(models.EventQuestion).filter(
        models.EventQuestion.event_id == event_id
    ).order_by(
        models.EventQuestion.round_number,
        models.EventQuestion.question_order
    ).all()


def create_event_question(db: Session, event_question: schemas.EventQuestionCreate):
    db_event_question = models.EventQuestion(
        event_id=event_question.event_id,
        question_id=event_question.question_id,
        round_number=event_question.round_number,
        question_order=event_question.question_order
    )
    db.add(db_event_question)
    db.commit()
    db.refresh(db_event_question)
    return db_event_question


def delete_event_question(db: Session, event_question_id: int):
    db_eq = db.query(models.EventQuestion).filter(
        models.EventQuestion.id == event_question_id
    ).first()
    if db_eq:
        db.delete(db_eq)
        db.commit()
    return db_eq


# ========== TEAM ANSWER CRUD ==========

def get_team_answers(db: Session, team_id: int):
    return db.query(models.TeamAnswer).filter(
        models.TeamAnswer.team_id == team_id
    ).all()


def get_question_answers(db: Session, question_id: int, event_id: int):
    return db.query(models.TeamAnswer).filter(
        models.TeamAnswer.question_id == question_id,
        models.TeamAnswer.event_id == event_id
    ).all()


def create_team_answer(db: Session, answer: schemas.TeamAnswerCreate):
    db_answer = models.TeamAnswer(
        team_id=answer.team_id,
        question_id=answer.question_id,
        event_id=answer.event_id,
        answer_given=answer.answer_given,
        points_earned=answer.points_earned,
        is_correct=answer.is_correct
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def update_team_answer(db: Session, answer_id: int, answer: schemas.TeamAnswerUpdate):
    db_answer = db.query(models.TeamAnswer).filter(
        models.TeamAnswer.id == answer_id
    ).first()
    if db_answer:
        update_data = answer.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_answer, key, value)
        db.commit()
        db.refresh(db_answer)
    return db_answer
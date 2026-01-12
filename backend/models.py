"""
Trivia Question Tracker - Database Models
SQLAlchemy ORM models for the trivia application
"""

from sqlalchemy import Column, Integer, String, Text, Float, Boolean, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import date

Base = declarative_base()


class Host(Base):
    """Tracks individuals who host trivia events"""
    __tablename__ = 'host'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=True)
    events_hosted = Column(Integer, default=0)
    date_onboarded = Column(Date, nullable=False, default=date.today)
    notes = Column(Text, nullable=True)
    
    # Relationships
    events = relationship("TriviaEvent", back_populates="host")
    questions_created = relationship("Question", back_populates="created_by")
    
    def __repr__(self):
        return f"<Host(name='{self.name}', events_hosted={self.events_hosted})>"


class Question(Base):
    """Stores all trivia questions"""
    __tablename__ = 'questions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    question_text = Column(Text, nullable=False)
    correct_answer = Column(Text, nullable=False)
    category = Column(String(100), nullable=False)
    difficulty_rating = Column(Float, nullable=True)  # 0.0-1.0, calculated from performance
    points_possible = Column(Integer, default=1)
    date_created = Column(Date, nullable=False, default=date.today)
    created_by_host_id = Column(Integer, ForeignKey('host.id'), nullable=True)
    is_multi_part = Column(Boolean, default=False)
    multi_part_details = Column(Text, nullable=True)  # JSON string for complex questions
    notes = Column(Text, nullable=True)
    
    # Relationships
    created_by = relationship("Host", back_populates="questions_created")
    event_questions = relationship("EventQuestion", back_populates="question")
    team_answers = relationship("TeamAnswer", back_populates="question")
    
    def __repr__(self):
        return f"<Question(id={self.id}, category='{self.category}', points={self.points_possible})>"


class TriviaEvent(Base):
    """Tracks individual trivia nights"""
    __tablename__ = 'trivia_events'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_name = Column(String(200), nullable=False)
    event_date = Column(Date, nullable=False)
    location = Column(String(200), nullable=True)
    num_teams = Column(Integer, nullable=True)
    host_id = Column(Integer, ForeignKey('host.id'), nullable=True)
    total_rounds = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    
    # Relationships
    host = relationship("Host", back_populates="events")
    teams = relationship("Team", back_populates="event", cascade="all, delete-orphan")
    event_questions = relationship("EventQuestion", back_populates="event", cascade="all, delete-orphan")
    team_answers = relationship("TeamAnswer", back_populates="event", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<TriviaEvent(name='{self.event_name}', date={self.event_date})>"


class Team(Base):
    """Tracks teams that participated in events"""
    __tablename__ = 'teams'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    team_name = Column(String(200), nullable=False)
    event_id = Column(Integer, ForeignKey('trivia_events.id', ondelete='CASCADE'), nullable=False)
    final_score = Column(Integer, nullable=True)
    final_rank = Column(Integer, nullable=True)
    
    # Relationships
    event = relationship("TriviaEvent", back_populates="teams")
    answers = relationship("TeamAnswer", back_populates="team", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Team(name='{self.team_name}', score={self.final_score})>"


class EventQuestion(Base):
    """Links questions to specific events and tracks their usage"""
    __tablename__ = 'event_questions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey('trivia_events.id', ondelete='CASCADE'), nullable=False)
    question_id = Column(Integer, ForeignKey('questions.id'), nullable=False)
    round_number = Column(Integer, nullable=False)
    question_order = Column(Integer, nullable=False)
    
    # Relationships
    event = relationship("TriviaEvent", back_populates="event_questions")
    question = relationship("Question", back_populates="event_questions")
    
    def __repr__(self):
        return f"<EventQuestion(event_id={self.event_id}, round={self.round_number}, order={self.question_order})>"


class TeamAnswer(Base):
    """Records each team's answer to each question"""
    __tablename__ = 'team_answers'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    team_id = Column(Integer, ForeignKey('teams.id', ondelete='CASCADE'), nullable=False)
    question_id = Column(Integer, ForeignKey('questions.id'), nullable=False)
    event_id = Column(Integer, ForeignKey('trivia_events.id', ondelete='CASCADE'), nullable=False)
    answer_given = Column(Text, nullable=True)
    points_earned = Column(Integer, default=0)
    is_correct = Column(Boolean, default=False)
    
    # Relationships
    team = relationship("Team", back_populates="answers")
    question = relationship("Question", back_populates="team_answers")
    event = relationship("TriviaEvent", back_populates="team_answers")
    
    def __repr__(self):
        return f"<TeamAnswer(team_id={self.team_id}, question_id={self.question_id}, correct={self.is_correct})>"
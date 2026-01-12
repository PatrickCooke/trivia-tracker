"""
Trivia Question Tracker - Pydantic Schemas
Data validation and serialization schemas for API requests/responses
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date


# ========== HOST SCHEMAS ==========

class HostBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: Optional[str] = Field(None, max_length=200)
    notes: Optional[str] = None


class HostCreate(HostBase):
    pass


class HostUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    email: Optional[str] = Field(None, max_length=200)
    notes: Optional[str] = None


class Host(HostBase):
    id: int
    events_hosted: int = 0
    date_onboarded: date
    
    class Config:
        from_attributes = True


# ========== QUESTION SCHEMAS ==========

class QuestionBase(BaseModel):
    question_text: str = Field(..., min_length=1)
    correct_answer: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1, max_length=100)
    points_possible: int = Field(default=1, ge=1)
    is_multi_part: bool = False
    multi_part_details: Optional[str] = None
    notes: Optional[str] = None


class QuestionCreate(QuestionBase):
    created_by_host_id: Optional[int] = None


class QuestionUpdate(BaseModel):
    question_text: Optional[str] = Field(None, min_length=1)
    correct_answer: Optional[str] = Field(None, min_length=1)
    category: Optional[str] = Field(None, min_length=1, max_length=100)
    points_possible: Optional[int] = Field(None, ge=1)
    is_multi_part: Optional[bool] = None
    multi_part_details: Optional[str] = None
    notes: Optional[str] = None


class Question(QuestionBase):
    id: int
    difficulty_rating: Optional[float] = None
    date_created: date
    created_by_host_id: Optional[int] = None
    
    class Config:
        from_attributes = True


class QuestionWithUsage(Question):
    """Question with usage statistics"""
    times_used: int = 0
    last_used: Optional[date] = None


# ========== EVENT SCHEMAS ==========

class TriviaEventBase(BaseModel):
    event_name: str = Field(..., min_length=1, max_length=200)
    event_date: date
    location: Optional[str] = Field(None, max_length=200)
    num_teams: Optional[int] = Field(None, ge=0)
    total_rounds: Optional[int] = Field(None, ge=1)
    notes: Optional[str] = None


class TriviaEventCreate(TriviaEventBase):
    host_id: Optional[int] = None


class TriviaEventUpdate(BaseModel):
    event_name: Optional[str] = Field(None, min_length=1, max_length=200)
    event_date: Optional[date] = None
    location: Optional[str] = Field(None, max_length=200)
    num_teams: Optional[int] = Field(None, ge=0)
    total_rounds: Optional[int] = Field(None, ge=1)
    notes: Optional[str] = None
    host_id: Optional[int] = None


class TriviaEvent(TriviaEventBase):
    id: int
    host_id: Optional[int] = None
    
    class Config:
        from_attributes = True


# ========== TEAM SCHEMAS ==========

class TeamBase(BaseModel):
    team_name: str = Field(..., min_length=1, max_length=200)
    event_id: int


class TeamCreate(TeamBase):
    pass


class TeamUpdate(BaseModel):
    team_name: Optional[str] = Field(None, min_length=1, max_length=200)
    final_score: Optional[int] = Field(None, ge=0)
    final_rank: Optional[int] = Field(None, ge=1)


class Team(TeamBase):
    id: int
    final_score: Optional[int] = None
    final_rank: Optional[int] = None
    
    class Config:
        from_attributes = True


# ========== EVENT QUESTION SCHEMAS ==========

class EventQuestionBase(BaseModel):
    event_id: int
    question_id: int
    round_number: int = Field(..., ge=1)
    question_order: int = Field(..., ge=1)


class EventQuestionCreate(EventQuestionBase):
    pass


class EventQuestion(EventQuestionBase):
    id: int
    
    class Config:
        from_attributes = True


class EventQuestionDetail(EventQuestion):
    """Event question with full question details"""
    question: Question


# ========== TEAM ANSWER SCHEMAS ==========

class TeamAnswerBase(BaseModel):
    team_id: int
    question_id: int
    event_id: int
    answer_given: Optional[str] = None
    points_earned: int = Field(default=0, ge=0)
    is_correct: bool = False


class TeamAnswerCreate(TeamAnswerBase):
    pass


class TeamAnswerUpdate(BaseModel):
    answer_given: Optional[str] = None
    points_earned: Optional[int] = Field(None, ge=0)
    is_correct: Optional[bool] = None


class TeamAnswer(TeamAnswerBase):
    id: int
    
    class Config:
        from_attributes = True


# ========== RESPONSE MODELS ==========

class QuestionListResponse(BaseModel):
    """Response for listing questions with pagination"""
    questions: List[Question]
    total: int
    page: int
    page_size: int


class CategoryStats(BaseModel):
    """Statistics for a question category"""
    category: str
    question_count: int
    total_points: int
    avg_difficulty: Optional[float] = None


class EventSummary(BaseModel):
    """Summary statistics for an event"""
    event: TriviaEvent
    total_questions: int
    total_possible_points: int
    num_teams: int
    questions_by_round: dict  # {round_number: count}
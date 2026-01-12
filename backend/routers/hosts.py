"""
Trivia Question Tracker - Hosts Router
API endpoints for managing trivia hosts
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


@router.get("/", response_model=List[schemas.Host])
def list_hosts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get a list of all hosts"""
    return crud.get_hosts(db, skip=skip, limit=limit)


@router.get("/{host_id}", response_model=schemas.Host)
def get_host(host_id: int, db: Session = Depends(get_db)):
    """Get a specific host by ID"""
    host = crud.get_host(db, host_id)
    if not host:
        raise HTTPException(status_code=404, detail="Host not found")
    return host


@router.post("/", response_model=schemas.Host, status_code=201)
def create_host(host: schemas.HostCreate, db: Session = Depends(get_db)):
    """Create a new host"""
    return crud.create_host(db, host)


@router.put("/{host_id}", response_model=schemas.Host)
def update_host(
    host_id: int,
    host: schemas.HostUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing host"""
    db_host = crud.update_host(db, host_id, host)
    if not db_host:
        raise HTTPException(status_code=404, detail="Host not found")
    return db_host


@router.delete("/{host_id}", response_model=schemas.Host)
def delete_host(host_id: int, db: Session = Depends(get_db)):
    """Delete a host"""
    db_host = crud.delete_host(db, host_id)
    if not db_host:
        raise HTTPException(status_code=404, detail="Host not found")
    return db_host
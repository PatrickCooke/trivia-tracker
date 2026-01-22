# FastAPI Backend Setup Instructions

## Directory Structure

Create this folder structure in your project:

```
trivia-tracker/
├── backend/
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── hosts.py
│   │   ├── questions.py
│   │   ├── events.py
│   │   └── teams.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── crud.py
│   ├── import_all_questions.py
│   ├── requirements.txt
│   └── trivia.db (created automatically)
└── README.md
```

## File Placement

1. **routers/__init__.py** - Create an empty file (just to make it a Python package)

2. **routers/hosts.py** - Copy the "Hosts Router" artifact

3. **routers/questions.py** - Copy the "Questions Router" artifact

4. **routers/events.py** - Copy the "Events Router" artifact

5. **routers/teams.py** - Copy the "Teams Router" artifact

6. **main.py** - Copy the "FastAPI Main Application" artifact

7. **schemas.py** - Copy the "Pydantic Schemas" artifact

8. **crud.py** - Copy the "CRUD Operations" artifact

9. **models.py** - Already created earlier

10. **database.py** - Already created earlier

11. **import_all_questions.py** - Already created earlier

12. **requirements.txt** - Already created earlier

## Installation Steps

### 1. Navigate to backend folder
```bash
cd trivia-tracker/backend
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Import your questions
```bash
python import_all_questions.py
```

### 4. Start the FastAPI server
```bash
python main.py
```

Or use uvicorn directly:
```bash
uvicorn main:app --reload
```

## Testing Your API

Once the server is running, you can access:

- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)
- **Root Endpoint**: http://localhost:8000/

### Example API Calls

**Get all questions:**
```bash
curl http://localhost:8000/api/questions/
```

**Get questions by category:**
```bash
curl http://localhost:8000/api/questions/?category=History
```

**Search questions:**
```bash
curl http://localhost:8000/api/questions/?search=pyramid
```

**Get a specific question:**
```bash
curl http://localhost:8000/api/questions/1
```

**Create a new question:**
```bash
curl -X POST http://localhost:8000/api/questions/ \
  -H "Content-Type: application/json" \
  -d '{
    "question_text": "What is the capital of France?",
    "correct_answer": "Paris",
    "category": "Geography",
    "points_possible": 1
  }'
```

**Get all events:**
```bash
curl http://localhost:8000/api/events/
```

**Get all categories:**
```bash
curl http://localhost:8000/api/questions/categories
```

## API Endpoints Summary

### Hosts
- `GET /api/hosts/` - List all hosts
- `GET /api/hosts/{id}` - Get specific host
- `POST /api/hosts/` - Create host
- `PUT /api/hosts/{id}` - Update host
- `DELETE /api/hosts/{id}` - Delete host

### Questions
- `GET /api/questions/` - List questions (with filters)
- `GET /api/questions/categories` - Get all categories
- `GET /api/questions/{id}` - Get specific question
- `GET /api/questions/{id}/usage` - Get usage statistics
- `POST /api/questions/` - Create question
- `PUT /api/questions/{id}` - Update question
- `DELETE /api/questions/{id}` - Delete question

### Events
- `GET /api/events/` - List all events
- `GET /api/events/{id}` - Get specific event
- `GET /api/events/{id}/questions` - Get event's questions
- `POST /api/events/` - Create event
- `POST /api/events/{id}/questions` - Add question to event
- `PUT /api/events/{id}` - Update event
- `DELETE /api/events/{id}` - Delete event

### Teams
- `GET /api/teams/?event_id={id}` - Get teams for event
- `GET /api/teams/{id}` - Get specific team
- `GET /api/teams/{id}/answers` - Get team's answers
- `POST /api/teams/` - Create team
- `POST /api/teams/{id}/answers` - Record answer
- `PUT /api/teams/{id}` - Update team
- `PUT /api/teams/answers/{id}` - Update answer
- `DELETE /api/teams/{id}` - Delete team

## Next Steps

Once your backend is running:

1. Test the endpoints using the Swagger UI at http://localhost:8000/docs
2. Try creating an event via the API
3. Add teams to the event
4. Record some answers
5. Move on to building the React frontend!

## Troubleshooting

**Port already in use?**
```bash
# Use a different port
uvicorn main:app --reload --port 8001
```

**Database errors?**
```bash
# Delete and recreate the database
rm trivia.db
python import_all_questions.py
```

**Module import errors?**
Make sure you're in the `backend/` directory and all files are in the right places.
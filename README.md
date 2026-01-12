# Trivia Question Tracker

A full-stack application for managing trivia questions, tracking events, recording team answers, and analyzing question difficulty based on performance data.

## 🎯 Project Overview

This application helps trivia hosts:
- Store and organize trivia questions by category
- Create and manage trivia events
- Track team participation and answers
- Analyze question difficulty based on success rates
- Reuse questions across multiple events

## 🏗️ Technology Stack

### Backend
- **Python 3.10+**
- **FastAPI** - Modern web framework for building APIs
- **SQLAlchemy** - ORM for database management
- **SQLite** - Local database (portable, no setup required)
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend (Planned)
- React 18+
- Vite
- Tailwind CSS (or similar)

## 📁 Project Structure

```
trivia-tracker/
├── backend/
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── hosts.py          # Host management endpoints
│   │   ├── questions.py       # Question CRUD & search
│   │   ├── events.py          # Event management
│   │   └── teams.py           # Team & answer tracking
│   ├── main.py                # FastAPI application entry point
│   ├── models.py              # SQLAlchemy database models
│   ├── schemas.py             # Pydantic validation schemas
│   ├── database.py            # Database connection & session
│   ├── crud.py                # Database operations
│   ├── import_all_questions.py # Script to import initial questions
│   ├── requirements.txt       # Python dependencies
│   └── trivia.db              # SQLite database (auto-generated)
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone or download the project**
   ```bash
   cd trivia-tracker/backend
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Activate it:
   # On Mac/Linux:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Import initial questions**
   ```bash
   python import_all_questions.py
   ```
   This creates the database and imports 36 trivia questions across 4 categories.

5. **Start the server**
   ```bash
   python main.py
   ```
   Or:
   ```bash
   uvicorn main:app --reload
   ```

6. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc
   - Root Endpoint: http://localhost:8000/

## 📊 Database Schema

The application uses 6 main tables:

- **host** - Trivia hosts/organizers
- **questions** - All trivia questions with categories and points
- **trivia_events** - Individual trivia nights/events
- **teams** - Teams participating in events
- **event_questions** - Links questions to events (which questions were asked when)
- **team_answers** - Records each team's answer to each question

## 🔌 API Endpoints

### Hosts
- `GET /api/hosts/` - List all hosts
- `GET /api/hosts/{id}` - Get specific host
- `POST /api/hosts/` - Create new host
- `PUT /api/hosts/{id}` - Update host
- `DELETE /api/hosts/{id}` - Delete host

### Questions
- `GET /api/questions/` - List questions (with filters: category, search, pagination)
- `GET /api/questions/categories` - Get all unique categories
- `GET /api/questions/{id}` - Get specific question
- `GET /api/questions/{id}/usage` - Get usage statistics for a question
- `POST /api/questions/` - Create new question
- `PUT /api/questions/{id}` - Update question
- `DELETE /api/questions/{id}` - Delete question

### Events
- `GET /api/events/` - List all events (newest first)
- `GET /api/events/{id}` - Get specific event
- `GET /api/events/{id}/questions` - Get all questions used in an event
- `POST /api/events/` - Create new event
- `POST /api/events/{id}/questions` - Add question to event
- `PUT /api/events/{id}` - Update event
- `DELETE /api/events/{id}` - Delete event

### Teams
- `GET /api/teams/?event_id={id}` - Get teams for an event
- `GET /api/teams/{id}` - Get specific team
- `GET /api/teams/{id}/answers` - Get all answers for a team
- `POST /api/teams/` - Create new team
- `POST /api/teams/{id}/answers` - Record team's answer
- `PUT /api/teams/{id}` - Update team (score, rank)
- `PUT /api/teams/answers/{id}` - Update an answer
- `DELETE /api/teams/{id}` - Delete team

## 🧪 Testing the API

### Using Swagger UI (Recommended for beginners)
1. Start the server
2. Open http://localhost:8000/docs
3. Click on any endpoint to test it
4. Click "Try it out" → Fill in parameters → Click "Execute"

### Using Postman
1. Import the Postman collection (available in project artifacts)
2. Start the server
3. Run requests from the collection

### Using cURL
```bash
# Get all questions
curl http://localhost:8000/api/questions/

# Get questions by category
curl http://localhost:8000/api/questions/?category=History

# Create a new question
curl -X POST http://localhost:8000/api/questions/ \
  -H "Content-Type: application/json" \
  -d '{
    "question_text": "What is the capital of France?",
    "correct_answer": "Paris",
    "category": "Geography",
    "points_possible": 1
  }'
```

## 📈 Current Features

✅ **Completed:**
- Database schema design and implementation
- Full CRUD API for all entities
- Question search and filtering by category
- Question usage tracking (see which events used which questions)
- Host management with automatic event counting
- Event management with question linking
- Team and answer tracking
- 36 sample trivia questions imported (History, Bible, Pop Culture, Science)

🚧 **In Progress:**
- React frontend interface

📋 **Planned:**
- Analytics endpoints (question difficulty calculation)
- Question difficulty ratings based on team performance
- Category statistics
- Event summaries and reports
- Desktop app packaging (PyInstaller)
- Optional web deployment (PythonAnywhere or Fly.io)

## 🗃️ Sample Data

The database includes 36 trivia questions across 4 categories:
- **History**: 9 questions (19 points total)
- **Bible**: 9 questions (17 points total)
- **Pop Culture**: 9 questions (27 points total)
- **Science**: 9 questions (20 points total)

Includes both single-answer questions and multi-part questions (ordering, matching).

## 🛠️ Development Tips

### View Database Contents
- Use [DB Browser for SQLite](https://sqlitebrowser.org/) (recommended)
- Or VS Code extension: "SQLite Viewer"

### Auto-reload During Development
The `--reload` flag makes the server restart when you change code:
```bash
uvicorn main:app --reload
```

### Check Logs
Watch the terminal where uvicorn is running to see request logs and errors.

### Reset Database
If you need to start fresh:
```bash
rm trivia.db
python import_all_questions.py
```

## 🐛 Troubleshooting

**Server won't start - Port already in use:**
```bash
# Use a different port
uvicorn main:app --reload --port 8001
```

**Import errors:**
Make sure you're in the `backend/` directory and the virtual environment is activated.

**Database errors:**
Delete `trivia.db` and run `import_all_questions.py` again to recreate it.

**Module not found errors:**
```bash
pip install -r requirements.txt
```

## 📝 Next Steps

1. ✅ Backend API complete
2. 🔄 Build React frontend
3. 🔄 Add analytics features
4. 📦 Package as desktop app
5. 🌐 Deploy to web (optional)

## 🤝 Contributing

This is a personal project, but suggestions and improvements are welcome!

## 📄 License

Private project - All rights reserved.

## 📧 Contact

Questions or feedback? Reach out to the project maintainer.

---

**Last Updated:** January 11, 2025  
**Version:** 1.0.0 (Backend Complete)
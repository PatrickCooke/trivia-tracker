# React Frontend Setup Guide

## Step 1: Create the React Project

```bash
# In trivia-tracker/ folder (NOT backend)
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install axios react-router-dom
```

## Step 2: Project Structure

Create this folder structure inside `frontend/src/`:

```
frontend/src/
├── pages/
│   ├── QuestionList.jsx
│   ├── QuestionList.css
│   ├── QuestionDetail.jsx
│   ├── QuestionDetail.css
│   ├── CreateQuestion.jsx
│   ├── EditQuestion.jsx
│   ├── QuestionForm.css
│   ├── EventList.jsx
│   ├── EventList.css
│   ├── EventDetail.jsx
│   ├── EventDetail.css
│   ├── CreateEvent.jsx
│   └── TeamDetail.jsx
├── services/
│   └── api.js
├── App.jsx
├── App.css
└── main.jsx
```

## Step 3: Replace Files

### 1. Replace `src/App.jsx`
Copy the "App.jsx - Main React App" artifact

### 2. Create `src/services/api.js`
Copy the "api.js - API Service" artifact

### 3. Create `src/pages/QuestionList.jsx`
Copy the "QuestionList.jsx" artifact

### 4. Create `src/pages/QuestionDetail.jsx`
Copy the "QuestionDetail.jsx" artifact

### 5. Create `src/pages/CreateQuestion.jsx`
Copy the "CreateQuestion.jsx" artifact

## Step 4: Create Basic CSS Files

### `src/App.css`
```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
  background-color: #f5f5f5;
}

.app {
  min-height: 100vh;
}

.navbar {
  background-color: #2563eb;
  color: white;
  padding: 1rem 0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.nav-logo {
  font-size: 1.5rem;
  font-weight: bold;
  color: white;
  text-decoration: none;
}

.nav-menu {
  list-style: none;
  display: flex;
  gap: 2rem;
  align-items: center;
}

.nav-link {
  color: white;
  text-decoration: none;
  transition: opacity 0.2s;
}

.nav-link:hover {
  opacity: 0.8;
}

.nav-button {
  background-color: rgba(255,255,255,0.2);
  padding: 0.5rem 1rem;
  border-radius: 4px;
}

.nav-button:hover {
  background-color: rgba(255,255,255,0.3);
}

.main-content {
  max-width: 1200px;
  margin: 2rem auto;
  padding: 0 2rem;
}

.loading, .error {
  text-align: center;
  padding: 2rem;
  font-size: 1.2rem;
}

.error {
  color: #dc2626;
}

.btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  text-decoration: none;
  display: inline-block;
  transition: background-color 0.2s;
}

.btn-primary {
  background-color: #2563eb;
  color: white;
}

.btn-primary:hover {
  background-color: #1d4ed8;
}

.btn-secondary {
  background-color: #6b7280;
  color: white;
}

.btn-secondary:hover {
  background-color: #4b5563;
}

.btn-danger {
  background-color: #dc2626;
  color: white;
}

.btn-danger:hover {
  background-color: #b91c1c;
}

.btn-small {
  padding: 0.25rem 0.75rem;
  font-size: 0.875rem;
}
```

### `src/pages/QuestionList.css`
```css
.question-list-page {
  padding: 1rem 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.page-header h1 {
  font-size: 2rem;
  color: #1f2937;
}

.filters {
  display: flex;
  gap: 2rem;
  margin-bottom: 1.5rem;
  padding: 1rem;
  background: white;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.filter-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  flex: 1;
}

.filter-group label {
  font-weight: 600;
  font-size: 0.875rem;
  color: #374151;
}

.filter-group select,
.filter-group input {
  padding: 0.5rem;
  border: 1px solid #d1d5db;
  border-radius: 4px;
  font-size: 1rem;
}

.question-count {
  margin-bottom: 1rem;
  color: #6b7280;
  font-size: 0.875rem;
}

.question-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.question-card {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  transition: box-shadow 0.2s;
}

.question-card:hover {
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

.question-header {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.category-badge,
.points-badge,
.multi-part-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
}

.category-badge {
  background-color: #dbeafe;
  color: #1e40af;
}

.points-badge {
  background-color: #fef3c7;
  color: #92400e;
}

.multi-part-badge {
  background-color: #fce7f3;
  color: #9f1239;
}

.question-text {
  display: block;
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.75rem;
  text-decoration: none;
}

.question-text:hover {
  color: #2563eb;
}

.question-answer,
.question-notes {
  margin-bottom: 0.75rem;
  color: #4b5563;
  font-size: 0.875rem;
}

.question-actions {
  display: flex;
  gap: 0.5rem;
  margin-top: 1rem;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  background: white;
  border-radius: 8px;
}

.empty-state p {
  margin-bottom: 1rem;
  color: #6b7280;
}
```

### `src/pages/QuestionDetail.css`
```css
.question-detail-page {
  padding: 1rem 0;
}

.back-link {
  color: #2563eb;
  text-decoration: none;
  display: inline-block;
  margin-bottom: 1rem;
  font-weight: 500;
}

.back-link:hover {
  text-decoration: underline;
}

.header-actions {
  display: flex;
  gap: 1rem;
}

.question-card-large {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  margin-bottom: 2rem;
}

.question-meta {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.category-badge-large,
.points-badge-large,
.multi-part-badge-large {
  padding: 0.5rem 1rem;
  border-radius: 16px;
  font-size: 0.875rem;
  font-weight: 600;
}

.category-badge-large {
  background-color: #dbeafe;
  color: #1e40af;
}

.points-badge-large {
  background-color: #fef3c7;
  color: #92400e;
}

.multi-part-badge-large {
  background-color: #fce7f3;
  color: #9f1239;
}

.question-text-large {
  font-size: 1.5rem;
  color: #1f2937;
  margin-bottom: 2rem;
  line-height: 1.6;
}

.answer-section,
.notes-section,
.multi-part-section {
  margin-bottom: 2rem;
}

.answer-section h3,
.notes-section h3,
.multi-part-section h3 {
  font-size: 1.125rem;
  color: #374151;
  margin-bottom: 0.75rem;
}

.answer-text,
.notes-text {
  color: #1f2937;
  line-height: 1.6;
}

.multi-part-data {
  background: #f3f4f6;
  padding: 1rem;
  border-radius: 4px;
  overflow-x: auto;
}

.metadata-section {
  display: flex;
  gap: 2rem;
  padding-top: 1rem;
  border-top: 1px solid #e5e7eb;
  color: #6b7280;
  font-size: 0.875rem;
}

.usage-section {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.usage-section h3 {
  font-size: 1.25rem;
  margin-bottom: 1rem;
  color: #1f2937;
}

.no-usage {
  color: #6b7280;
  font-style: italic;
}

.usage-count {
  color: #374151;
  margin-bottom: 1rem;
  font-weight: 500;
}

.event-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.event-card {
  padding: 1rem;
  background: #f9fafb;
  border-radius: 4px;
  text-decoration: none;
  color: inherit;
  transition: background-color 0.2s;
}

.event-card:hover {
  background: #f3f4f6;
}

.event-name {
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.25rem;
}

.event-details {
  font-size: 0.875rem;
  color: #6b7280;
}
```

### `src/pages/QuestionForm.css`
```css
.question-form-page {
  padding: 1rem 0;
  max-width: 800px;
}

.question-form {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.error-message {
  background: #fee2e2;
  color: #991b1b;
  padding: 1rem;
  border-radius: 4px;
  margin-bottom: 1.5rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  font-weight: 600;
  color: #374151;
  margin-bottom: 0.5rem;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #d1d5db;
  border-radius: 4px;
  font-size: 1rem;
  font-family: inherit;
}

.form-group textarea {
  resize: vertical;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
}

.checkbox-group label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
}

.checkbox-group input[type="checkbox"] {
  width: auto;
  cursor: pointer;
}

.form-help {
  display: block;
  margin-top: 0.25rem;
  font-size: 0.875rem;
  color: #6b7280;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 1px solid #e5e7eb;
}
```

## Step 5: Create Remaining Component Files

I'll provide the remaining components in follow-up artifacts. For now, create empty placeholder files:

```bash
cd frontend/src/pages

# Create placeholder files
touch EditQuestion.jsx EventList.jsx EventList.css EventDetail.jsx EventDetail.css CreateEvent.jsx TeamDetail.jsx
```

## Step 6: Update main.jsx

Replace `src/main.jsx` with:

```javascript
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

## Step 7: Run Both Servers

### Terminal 1 - Backend:
```bash
cd trivia-tracker/backend
python main.py
```

### Terminal 2 - Frontend:
```bash
cd trivia-tracker/frontend
npm run dev
```

Frontend will be at: http://localhost:5173
Backend API at: http://localhost:8000

## What You Can Do Now

✅ View all questions
✅ Filter by category
✅ Search questions
✅ View question details
✅ See question usage in events
✅ Create new questions
✅ Edit questions (next)
✅ Delete questions

## Next Steps

Let me know when you're ready and I'll provide:
1. EditQuestion.jsx component
2. Event management components (list, detail, create)
3. Team detail component
4. Scoreboard functionality
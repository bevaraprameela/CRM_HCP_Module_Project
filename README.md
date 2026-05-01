# AI-First CRM – HCP (Healthcare Professional) Module
## Log Interaction Screen

A production-ready, AI-powered Healthcare Professional (HCP) CRM system with dual interaction logging modes: structured forms and conversational chat interfaces. Built with LangGraph for intelligent workflow orchestration and Groq API for fast AI processing.

---

## 🎯 Project Overview

This application allows healthcare organizations to efficiently log, track, and analyze interactions with healthcare professionals (doctors, nurses, specialists, etc.). It features:

- **Dual Input Modes**: Structured form and conversational chat interfaces
- **AI-Powered Extraction**: Automatically extracts key information from interaction notes
- **Sentiment Analysis**: Real-time sentiment classification (Positive/Neutral/Negative)
- **LangGraph Workflow**: Multi-step agent with 5 specialized tools
- **Fast API Processing**: Powered by Groq's gemma2-9b-it model for instant responses
- **Modern UI**: Clean, responsive dashboard with real-time updates

---

## 📋 Tech Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development and building
- **Redux Toolkit** for state management
- **Tailwind CSS** for styling
- **Google Inter** font for modern typography
- **Axios** for API communication
- **React Hot Toast** for notifications

### Backend
- **FastAPI** (Python) for REST API
- **SQLAlchemy ORM** for database interactions
- **PostgreSQL/MySQL** for persistent storage
- **Pydantic** for data validation

### AI Layer
- **LangGraph** for workflow orchestration
- **Groq API** with `gemma2-9b-it` model (or `llama-3.3-70b-versatile`)
- **LangChain** for LLM integration
- **Langchain-Groq** for Groq provider

---

## 🏗️ Project Structure

```
CRM HCP_project/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI application entry point
│   │   ├── config/
│   │   │   ├── settings.py        # Configuration management
│   │   │   └── __init__.py
│   │   ├── database/
│   │   │   ├── db.py              # Database setup & session management
│   │   │   └── __init__.py
│   │   ├── models/
│   │   │   ├── interaction.py     # SQLAlchemy models
│   │   │   └── __init__.py
│   │   ├── services/
│   │   │   ├── llm_service.py     # LLM integration
│   │   │   ├── interaction_service.py  # Business logic
│   │   │   └── __init__.py
│   │   ├── routes/
│   │   │   ├── interaction_routes.py   # REST endpoints
│   │   │   ├── workflow_routes.py      # Workflow endpoints
│   │   │   └── __init__.py
│   │   └── langgraph/
│   │       ├── tools.py           # 5 specialized tools
│   │       ├── agent.py           # LangGraph workflow
│   │       └── __init__.py
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example               # Environment variables template
│   └── README_BACKEND.md          # Backend documentation
│
└── frontend/
    ├── src/
    │   ├── api/
    │   │   ├── client.ts          # Axios API client
    │   │   └── __init__.ts
    │   ├── components/
    │   │   ├── ModeToggle.tsx      # Form/Chat mode switcher
    │   │   ├── LogForm.tsx         # Structured form component
    │   │   ├── ChatInterface.tsx   # Chat UI component
    │   │   ├── InteractionList.tsx # Data table component
    │   │   ├── InteractionDetail.tsx # Modal detail view
    │   │   └── index.ts            # Component exports
    │   ├── pages/
    │   │   ├── Dashboard.tsx       # Dashboard page
    │   │   ├── LogInteractionPage.tsx  # Main interaction page
    │   │   └── index.ts
    │   ├── store/
    │   │   ├── index.ts            # Redux store setup
    │   │   ├── interactionsSlice.ts    # Interactions state
    │   │   └── chatSlice.ts        # Chat state
    │   ├── hooks/
    │   │   ├── useRedux.ts         # Redux hooks
    │   │   └── index.ts
    │   ├── App.tsx                 # Main app component
    │   ├── main.tsx                # React entry point
    │   └── index.css               # Global styles
    ├── public/                      # Static assets
    ├── index.html                  # HTML template
    ├── package.json                # Dependencies
    ├── vite.config.ts              # Vite configuration
    ├── tailwind.config.js          # Tailwind configuration
    ├── postcss.config.js           # PostCSS configuration
    ├── tsconfig.json               # TypeScript configuration
    └── tsconfig.node.json          # TypeScript node config
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+ (or MySQL 8+)
- Groq API Key

### Backend Setup

#### 1. Clone and Navigate
```bash
cd backend
```

#### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Configure Environment
```bash
cp .env.example .env
# Edit .env with your configuration
```

**.env Configuration:**
```
DATABASE_URL=postgresql://username:password@localhost:5432/crm_hcp_db
GROQ_API_KEY=your-groq-api-key-here
DEBUG=True
ENVIRONMENT=development
```

#### 5. Setup Database
```bash
# Create database (if using PostgreSQL)
psql -U postgres -c "CREATE DATABASE crm_hcp_db;"

# Start the backend
python -m uvicorn app.main:app --reload
```

Backend runs on: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Frontend Setup

#### 1. Navigate to Frontend
```bash
cd ../frontend
```

#### 2. Install Dependencies
```bash
npm install
```

#### 3. Create Environment File
```bash
# Create .env.local (optional)
REACT_APP_API_URL=http://localhost:8000/api
```

#### 4. Start Development Server
```bash
npm run dev
```

Frontend runs on: `http://localhost:5173`

#### 5. Build for Production
```bash
npm run build
```

---

## 🤖 LangGraph Agent Architecture

### Overview
The LangGraph agent orchestrates the interaction workflow with intelligent tool selection and execution.

### Graph Structure

```
INPUT NODE
    ↓
EXTRACTION NODE (LLM Analysis)
    ↓
[Conditional Branch]
    ├─→ TOOL NODE (Execute Selected Tool)
    │       ├─ log_interaction_tool
    │       ├─ edit_interaction_tool
    │       ├─ fetch_hcp_history_tool
    │       ├─ generate_followup_suggestions_tool
    │       └─ sentiment_analysis_tool
    │       ↓
    ├─→ Back to EXTRACTION (loop for multi-step)
    │
    └─→ RESPONSE NODE (Final Answer)
            ↓
        END
```

### The 5 Tools

#### 1. **LogInteractionTool**
- **Input**: Raw text or structured data
- **Function**: Extracts HCP info, creates database record
- **Output**: Interaction ID, extracted summary, sentiment
- **Use Case**: Save new interactions from chat or form

```python
log_interaction_tool(
    raw_text="Spoke with Dr. Smith about patient outcomes",
    hcp_name="Dr. Sarah Smith",
    notes="Discussed recent case studies",
    interaction_type="call"
)
```

#### 2. **EditInteractionTool**
- **Input**: Interaction ID and update fields
- **Function**: Modifies existing interaction records
- **Output**: Updated interaction data
- **Use Case**: Correct or enhance logged interactions

```python
edit_interaction_tool(
    interaction_id=1,
    updates={"sentiment": "positive", "follow_up": "Send materials"}
)
```

#### 3. **FetchHCPHistoryTool**
- **Input**: HCP name, optional limit
- **Function**: Retrieves all past interactions
- **Output**: List of interactions sorted by date
- **Use Case**: View HCP interaction timeline

```python
fetch_hcp_history_tool(
    hcp_name="Dr. Sarah Smith",
    limit=10
)
```

#### 4. **GenerateFollowUpSuggestionsTool**
- **Input**: HCP name, interaction notes, optional context
- **Function**: LLM-generated recommended next steps
- **Output**: List of suggested follow-up actions
- **Use Case**: Plan next touchpoints

```python
generate_followup_suggestions_tool(
    hcp_name="Dr. Sarah Smith",
    interaction_notes="Discussed patient outcomes"
)
```

#### 5. **SentimentAnalysisTool**
- **Input**: Text to analyze
- **Function**: Classifies sentiment
- **Output**: Sentiment classification (positive/neutral/negative)
- **Use Case**: Understand interaction tone

```python
sentiment_analysis_tool(
    text="Very satisfied with the partnership..."
)
```

### Workflow Example

**User Input:** "Log interaction: Had great call with Dr. Smith about new protocols. Very positive."

**Flow:**
1. INPUT NODE → Processes user message
2. EXTRACTION NODE → LLM determines: needs log_interaction_tool
3. TOOL NODE → Executes log_interaction_tool
   - Extracts: HCP="Dr. Smith", summary="Discussed new protocols", sentiment="positive"
   - Saves to DB
4. RESPONSE NODE → Returns confirmation
5. END

---

## 📡 API Endpoints

### Interactions
- `POST /api/interactions/log` - Log new interaction
- `POST /api/interactions/chat` - Chat-based logging
- `GET /api/interactions/` - List all interactions
- `GET /api/interactions/{id}` - Get specific interaction
- `PUT /api/interactions/{id}` - Update interaction
- `DELETE /api/interactions/{id}` - Delete interaction
- `GET /api/interactions/hcp/{name}` - Get HCP history
- `GET /api/interactions/sentiment/{sentiment}` - Filter by sentiment
- `POST /api/interactions/followup-suggestions` - Get suggestions

### Workflow
- `POST /api/workflow/process` - Process through LangGraph
- `GET /api/workflow/health` - Health check

### Request/Response Examples

#### Log Interaction
**Request:**
```json
POST /api/interactions/log
{
  "hcp_name": "Dr. Sarah Smith",
  "specialty": "Cardiology",
  "hospital_clinic": "Boston Medical Center",
  "interaction_type": "call",
  "notes": "Discussed patient outcomes and new treatment protocols",
  "follow_up_date": "2024-05-15T10:00:00"
}
```

**Response:**
```json
{
  "id": 1,
  "hcp_name": "Dr. Sarah Smith",
  "specialty": "Cardiology",
  "summary": "Dr. Smith discussed patient outcomes and new treatment protocols.",
  "sentiment": "positive",
  "follow_up": "Send updated protocol documents",
  "created_at": "2024-05-08T15:30:00"
}
```

#### Chat Interaction
**Request:**
```json
POST /api/interactions/chat
{
  "message": "Had excellent meeting with Dr. Johnson about collaborative research",
  "hcp_name": "Dr. Michael Johnson"
}
```

**Response:**
```json
{
  "status": "success",
  "extracted_data": {
    "hcp_name": "Dr. Michael Johnson",
    "summary": "Discussed collaborative research opportunities",
    "sentiment": "positive",
    "interaction_type": "visit"
  },
  "interaction_id": 2,
  "message": "Interaction extracted and logged successfully"
}
```

---

## 🎨 Frontend Features

### Dashboard
- **Statistics Cards**: Total interactions, sentiment breakdown
- **Recent Interactions**: Quick view of latest activity
- **Navigation**: Quick access to main features

### Log Interaction Screen

#### Form Mode
- **Structured Input Fields**:
  - HCP Name (required)
  - Specialty
  - Hospital/Clinic
  - Interaction Type (dropdown: Call/Visit/Email)
  - Notes (required, textarea)
  - Follow-up Date (optional)
- **AI-Powered Processing**: Automatic sentiment analysis
- **Submission**: One-click logging with loading states

#### Chat Mode
- **Conversational Interface**: Type naturally
- **Real-time Extraction**: AI extracts data as you type
- **Data Preview**: Shows extracted fields
- **Confirmation**: Review before saving
- **Message History**: Full conversation log

### Components
- **ModeToggle**: Switch between Form/Chat
- **LogForm**: Structured data input
- **ChatInterface**: Conversational UI
- **InteractionList**: Paginated table with filters
- **InteractionDetail**: Modal for detailed view

---

## 🔄 State Management (Redux)

### Interactions Slice
```typescript
state: {
  interactions: Interaction[],
  currentInteraction: Interaction | null,
  loading: boolean,
  error: string | null
}
```

### Chat Slice
```typescript
state: {
  messages: Message[],
  loading: boolean,
  error: string | null,
  mode: 'form' | 'chat'
}
```

---

## 🗄️ Database Schema

### Interactions Table
```sql
CREATE TABLE interactions (
  id SERIAL PRIMARY KEY,
  hcp_name VARCHAR(255) NOT NULL,
  specialty VARCHAR(255),
  hospital_clinic VARCHAR(255),
  interaction_type ENUM('visit', 'call', 'email'),
  notes TEXT NOT NULL,
  summary TEXT,
  sentiment ENUM('positive', 'neutral', 'negative'),
  follow_up VARCHAR(500),
  follow_up_date DATETIME,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX idx_hcp_name (hcp_name),
  INDEX idx_created_at (created_at)
);
```

---

## 💡 How LangGraph Works

### Node Types

1. **Input Node**: Accepts user input, preprocesses data
2. **Extraction Node**: LLM analyzes input, determines needed tool
3. **Tool Node**: Executes selected tool, returns results
4. **Response Node**: Formats final response

### Conditional Edges
- **After Extraction**: If tools needed → Tool Node, else → Response Node
- **After Tool Execution**: Loop back to Extraction or end

### Tool Binding
```python
llm_with_tools = llm.bind_tools(INTERACTION_TOOLS)
```

Each tool is a LangChain tool with:
- Input schema (Pydantic model)
- Execution logic
- Output structure

---

## 🎬 Demo Workflow

### Scenario 1: Structured Form Logging
1. User navigates to Log Interaction page
2. Selects "Structured Form" mode
3. Fills in HCP details and notes
4. Clicks "Log Interaction"
5. Backend processes through LangGraph
6. AI extracts sentiment and summary
7. Interaction saved and displayed

### Scenario 2: Chat-Based Logging
1. User selects "Chat Mode"
2. Types: "Great call with Dr. Smith about new treatment options"
3. AI extracts:
   - HCP: Dr. Smith
   - Type: Call
   - Sentiment: Positive
4. Extracted data displayed in preview
5. User clicks "Confirm & Save"
6. Interaction logged with metadata

### Scenario 3: Follow-up Suggestions
1. User views logged interaction
2. Clicks "Generate Suggestions"
3. LangGraph triggers GenerateFollowUpSuggestionsTool
4. LLM suggests:
   - "Schedule 30-day check-in"
   - "Send latest research materials"
5. Suggestions displayed in UI

---

## 🚀 Performance Optimization

### Frontend
- **Code Splitting**: Vite auto-splits routes
- **Lazy Loading**: Components loaded on demand
- **Redux Memoization**: Prevents unnecessary re-renders
- **Tailwind Purging**: Only includes used CSS

### Backend
- **Connection Pooling**: SQLAlchemy manages connections
- **Query Optimization**: Indexed frequently queried fields
- **Async Processing**: FastAPI handles concurrent requests
- **LLM Caching**: Reduces API calls for similar inputs

---

## 🔐 Security Considerations

- CORS enabled for frontend domains only
- Environment variables for sensitive data (API keys, DB credentials)
- Input validation with Pydantic
- SQL injection prevention via SQLAlchemy ORM
- API error handling without exposing internals

---

## 🧪 Testing

### Backend Testing
```bash
pip install pytest pytest-asyncio
pytest tests/
```

### Frontend Testing
```bash
npm test
```

---

## 📦 Deployment

### Docker Support
Backend includes Dockerfile for containerization:
```bash
docker build -t hcp-crm-backend .
docker run -p 8000:8000 hcp-crm-backend
```

### Production Checklist
- [ ] Set `DEBUG=False`
- [ ] Use production database
- [ ] Configure CORS properly
- [ ] Set strong secret keys
- [ ] Enable HTTPS
- [ ] Configure logging
- [ ] Set up monitoring/alerting

---

## 📞 Support & Documentation

- **API Docs**: Available at `/docs` (Swagger) and `/redoc` (ReDoc)
- **Code Comments**: Extensive inline documentation
- **Type Hints**: Full TypeScript/Python typing

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🤝 Contributing

Contributions welcome! Please:
1. Fork repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create pull request

---

## 📝 Version History

- **v1.0.0** (2024-05-08): Initial release
  - Dual input modes (Form + Chat)
  - 5 LangGraph tools
  - Full CRUD operations
  - Dashboard with analytics

---

**Built with ❤️ using LangGraph, FastAPI, and React**

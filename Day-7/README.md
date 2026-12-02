# BookMate AI – Day 7: Human-in-the-Loop Approval Workflow

## Project Overview

BookMate AI is an AI-powered ticket booking assistant project built using Python and LangGraph.

On Day 7, I implemented a **Human-in-the-Loop (HITL) workflow** where a booking must receive human approval before the Operations Agent can process it.

The main goal is to ensure that rejected bookings are never processed.

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq (project dependency)
- VS Code
- Git and GitHub
- Python Virtual Environment

## Project Structure

```text
BookMate-AI/
│
├── app.py
├── graph.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Workflow Architecture

```text
        Customer Request
               |
               v
        Booking Agent
               |
               v
        Human Approval
          interrupt()
               |
          +----+----+
          |         |
         YES        NO
          |         |
          v         v
     Operations   Stop
       Agent
          |
          v
         END
```

## Features Implemented

### 1. Booking Agent
- Receives the customer's booking request.
- Prepares booking information.
- Passes information through shared graph state.

### 2. Human-in-the-Loop Approval
- Uses LangGraph's `interrupt()` function.
- Pauses the workflow for human approval.
- Waits for a `yes` or `no` decision.

### 3. Checkpointing
- Implemented `InMemorySaver()`.
- Configured a thread ID to identify the workflow.
- Supports pausing and resuming the workflow.

### 4. Approval State Management

Used a shared state with `TypedDict`:

```python
class BookingState(TypedDict):
    message: str
    reply: str
    approved: bool
```

The `approved` field stores the customer's decision.

### 5. Operations Agent
- Reads the approval status.
- Processes the booking only when approval is `True`.
- Stops processing when approval is `False`.

## Test Results

### Test 1: Customer Approval

**Input:**
```text
yes
```

**Output:**
```text
Ticket successfully processed by Operations!

Approval Status:
True
```

### Test 2: Customer Rejection

**Input:**
```text
no
```

**Output:**
```text
Operations stopped. No ticket was saved.

Approval Status:
False
```

Both test cases executed successfully.

## Key Concepts Learned

- LangGraph StateGraph
- Nodes and Edges
- Shared State
- TypedDict
- Checkpointing
- InMemorySaver
- Thread ID
- Human-in-the-Loop (HITL)
- `interrupt()`
- `Command(resume=...)`
- Multi-node agent workflows

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Chanur-14/BookMate-AI.git
cd BookMate-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and add your Groq API key if required by the current project configuration.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
python app.py
```

## Learning Progress

**Day 7: Completed**

Implemented a working Human-in-the-Loop approval workflow using LangGraph.

## Future Improvements

- Save approved tickets in a JSON file or database.
- Add real bus, train and flight booking information.
- Integrate an LLM-powered conversational booking assistant.
- Build a supervisor agent to coordinate specialist agents.
- Add booking history and ticket management.

---

**Developer:** Chanur-14  
**Project:** BookMate AI  
**Learning Track:** Building AI Agents with LangChain and LangGraph

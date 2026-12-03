# BookMate AI – Day 8: Supervisor-Based AI Workforce

## Project Overview
BookMate AI is a beginner-friendly multi-agent ticket-booking assistant built using Python and LangGraph.

It uses a Supervisor Agent to coordinate specialized agents and route requests to the correct agent.

## Agents
1. **Sales Agent** – Handles ticket-booking requests.
2. **Marketing Agent** – Creates promotional travel posts.
3. **Approval Agent** – Requests human approval before processing bookings.
4. **Operations Agent** – Processes approved bookings.
5. **Decline Agent** – Handles unsupported or rejected requests.

## Technologies Used
- Python
- LangGraph
- LangChain
- Groq
- Pydantic
- Python-dotenv

## Features
- Supervisor-based agent routing
- Shared state between agents
- Human-in-the-loop approval
- Recursion limit
- Workflow logging
- Booking approval and rejection paths

## Project Structure

```text
BookMate-Ai/
├── data/
│   └── bookings.json
├── app.py
├── graph.py
├── team.py
├── agents.py
├── tools.py
├── requirements.txt
├── .gitignore
├── README.md
└── team.log
```

## How to Run
1. Install dependencies:

   `pip install -r requirements.txt`

2. Create a `.env` file and add your Groq API key if required by your configuration.

3. Run:

   `python app.py`

## Workflow Tests
- Booking approved – Passed
- Booking rejected – Passed
- Marketing request – Passed

## Note
This is an educational simulation. It does not connect to real ticket-booking services or issue real tickets.

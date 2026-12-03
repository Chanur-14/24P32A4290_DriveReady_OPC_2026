# BookMate AI – Multi-Agent Travel Booking Assistant

BookMate AI is a Python-based AI agent project that simulates a travel booking workflow for buses, trains, and flights.

## Features

- **Multi-Agent Architecture:** Supervisor, Sales, Marketing, Approval, Operations, and FAQ agents.
- **Pydantic Validation:** Validates passenger details, transport types, seat counts, and travel dates.
- **Fare Calculation:** Calculates estimated fares using sample transport rates.
- **Seat Availability:** Checks simulated seat capacity.
- **Human-in-the-Loop:** Requests approval before processing bookings.
- **JSON Persistence:** Saves approved bookings with unique booking IDs.
- **RAG with ChromaDB:** Retrieves relevant information from a sample travel FAQ knowledge base.
- **Logging:** Records workflow activity.

## Technologies Used

- Python
- LangGraph
- LangChain
- Pydantic
- ChromaDB
- JSON
- Logging

## Project Structure

```text
BookMate-AI/
│
├── app.py
├── agents.py
├── team.py
├── graph.py
├── schemas.py
├── tools.py
├── knowledge.py
├── test_schema.py
├── test_tools.py
├── test_availability.py
├── test_rag.py
├── requirements.txt
├── README.md
│
└── data/
    ├── bookings.json
    └── chroma/
```

## Installation

```bash
git clone https://github.com/Chanur-14/BookMate-AI.git
cd BookMate-AI

python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python app.py
```

## Important Note

This is an educational prototype. Fare calculation and seat availability use simulated data. It does not connect to real bus, train, or airline booking services.

## Future Improvements

- Live transport booking API integration
- Real-time seat availability
- LLM-based supervisor routing
- Multilingual support
- Improved travel knowledge base

## Author

Chanur

GitHub: https://github.com/Chanur-14

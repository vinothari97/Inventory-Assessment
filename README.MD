# Inventory Assessment Project

## Overview
This is a Inventory assessment project demonstrating REST API development capabilities.

## Project Structure
```
Inventory - Assessment/
├── main.py
├── requirements.txt
├── README.md
└── state.json
```

## Prerequisites
- Python 3.7+
- pip package manager

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI server:
```bash
python main.py
```


2. Access the application:
- API: http://localhost:3000
- Interactive Swagger docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## API Routes

### GET /
Returns a welcome message.

### POST /location
Creates a new location.
- Query parameter: `location` (string)
- If the location exists, returns a message; otherwise, creates it.

### DELETE /location
Deletes an existing location.
- Query parameter: `location` (string)
- If the location exists, deletes it; otherwise, returns a not found message.

### POST /inventory/{location_id}/{item}/{quantity}
Adds inventory to a location.
- Path parameters: `location_id` (string), `item` (string), `quantity` (int)
- Increases the quantity of the item at the location.

### DELETE /inventory/{location_id}/{item}/{quantity}
Removes inventory from a location.
- Path parameters: `location_id` (string), `item` (string), `quantity` (int)
- Decreases the quantity, but not below zero.

### POST /inventory/transfer/{src_location_id}/{dest_location_id}/{item}/{quantity}
Transfers inventory from one location to another.
- Path parameters: `src_location_id`, `dest_location_id`, `item`, `quantity`
- Moves the specified quantity of the item.

### GET /inventory/{location_id}
Gets the quantity of a specific item at a location.
- Path parameter: `location_id` (string)
- Query parameter: `item` (string)
- Returns the quantity or a not found message.


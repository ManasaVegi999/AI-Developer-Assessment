
# Structured Tool Calling and Function Execution

## 1. Project Overview

This project demonstrates an AI-powered maintenance assistant using Gemini function calling.

The application understands natural language requests, selects an appropriate Python function, validates its arguments and executes the function.

## 2. Technologies Used

- Python 3.12
- Google Gemini API
- Google GenAI SDK
- Pydantic
- SQLite (not used in this task)
- Python Logging
- JSON

## 3. Project Structure

task5_tool_calling/
|
|-- main.py
|-- tools.py
|-- requirements.txt
|-- .env
|-- .gitignore
|-- README.md
|-- tool_execution.log

## 4. Available Tools

### calculate_downtime()
Calculates financial losses caused by equipment downtime.

Arguments:
- hours
- cost_per_hour

### estimate_repair_cost()
Calculates total repair expenses.

Arguments:
- parts_cost
- labor_cost

### generate_summary()
Generates a shortened maintenance report summary.

Argument:
- report_text

## 5. Installation

Install dependencies:

pip install google-genai pydantic python-dotenv

Configure the Gemini API key in the .env file:

GEMINI_API_KEY=your_api_key

## 6. Execution

Run the application:

python main.py

Enter a natural language maintenance request.

## 7. Sample Test Cases

### Test 1: Downtime Cost

Input:
Calculate downtime cost for 5 hours at 2000 rupees per hour.

Expected result:
10000 rupees.

### Test 2: Repair Cost

Input:
Estimate repair cost with parts costing 3000 rupees and labour costing 1500 rupees.

Expected result:
4500 rupees.

### Test 3: Maintenance Summary

Input:
Summarize a report about an overheated motor and replacement of a damaged bearing.

Expected result:
A shortened maintenance report.

## 8. Validation and Error Handling

- Pydantic validates tool arguments.
- Invalid numeric values are rejected.
- Unknown tool names are rejected.
- Empty maintenance reports are rejected.
- Execution errors are logged.

## 9. Logging

The application maintains tool_execution.log.

It records:
- Model decisions
- Tool names
- Tool arguments
- Tool execution results
- Final model responses

## 10. Assumptions and Trade-offs

- Gemini is responsible for selecting tools.
- Python functions perform deterministic calculations.
- Pydantic provides strict argument validation.
- The application uses a local log file.
- An internet connection is required for Gemini API access.

## 11. Future Improvements

- Add more maintenance tools.
- Integrate a database for tool execution history.
- Add authentication and access control.
- Improve monitoring and error recovery.
- Build a web-based user interface.

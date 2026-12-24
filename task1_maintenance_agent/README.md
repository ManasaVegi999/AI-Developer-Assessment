
# Intelligent Maintenance Agent

## 1. Project Overview

The Intelligent Maintenance Agent is a Python-based application that processes industrial equipment maintenance complaints.

It classifies complaints into four categories:
- Electrical
- Mechanical
- Sensor
- Unknown

It also assigns a priority level:
- Low
- Medium
- High

The application generates structured JSON output and stores complaint details in an SQLite database.

## 2. Technologies Used

- Python 3.12
- SQLite
- JSON

## 3. Project Structure

task1_maintenance_agent/
|
|-- main.py
|-- classifier.py
|-- database.py
|-- requirements.txt
|-- maintenance.db
|-- README.md

## 4. Features

1. Accepts natural language maintenance complaints.
2. Classifies equipment issues.
3. Assigns priority levels.
4. Generates structured JSON output.
5. Stores complaint records in SQLite.

## 5. Installation and Setup

Clone the repository:

git clone <your-github-repository-url>

Navigate to the project folder:

cd task1_maintenance_agent

Create a virtual environment:

python -m venv venv

Activate the environment on Windows:

venv\Scripts\activate

## 6. How to Run

Execute:

python main.py

Enter a maintenance complaint when prompted.

## 7. Sample Input

The motor is overheating and making unusual noise.

## 8. Sample Output

{
    "complaint": "The motor is overheating and making unusual noise",
    "issue": "Mechanical",
    "priority": "High"
}

## 9. Database

SQLite is used to store maintenance complaints.

Table: complaints

Columns:
- id
- complaint
- issue
- priority
- created_at

## 10. Assumptions

- Classification is based on predefined keywords.
- Complaints are provided in English.
- Priority is assigned using predefined severity keywords.
- Unknown complaints are assigned the Unknown category.

## 11. Trade-offs

- Rule-based classification is simple and requires no external API.
- Keyword matching is fast and easy to maintain.
- It may not understand complex sentences or context.
- The system uses SQLite for lightweight local storage.

## 12. Future Improvements

- Integrate an LLM for better complaint understanding.
- Add more equipment categories and keywords.
- Improve priority prediction using severity analysis.
- Build a web-based interface.
- Add logging, authentication and production database support.

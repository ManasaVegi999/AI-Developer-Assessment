
import json

from classifier import classify_issue, assign_priority
from database import initialize_database, save_complaint


def main():

    # Initialize SQL database
    initialize_database()

    print("===================================")
    print("   INTELLIGENT MAINTENANCE AGENT")
    print("===================================")

    complaint = input("\nEnter maintenance complaint: ").strip()

    if not complaint:
        print("Error: Complaint cannot be empty.")
        return

    # Classify the issue
    issue = classify_issue(complaint)

    # Assign priority
    priority = assign_priority(complaint)

    # Create structured JSON output
    result = {
        "complaint": complaint,
        "issue": issue,
        "priority": priority
    }

    # Save result in SQL database
    save_complaint(complaint, issue, priority)

    # Display JSON output
    print("\nMaintenance Analysis Result:")
    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()


import os
import json
import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

# Configure logging
logging.basicConfig(
    filename="tool_execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


# 1. Define strict validation schemas

class DowntimeInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    hours: float = Field(gt=0)
    cost_per_hour: float = Field(ge=0)


class RepairInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    parts_cost: float = Field(ge=0)
    labor_cost: float = Field(ge=0)


class SummaryInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    report_text: str = Field(min_length=1)


# 2. Define function declarations for Gemini

tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="calculate_downtime",
            description="Calculate equipment downtime cost.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "hours": {"type": "number"},
                    "cost_per_hour": {"type": "number"}
                },
                "required": ["hours", "cost_per_hour"],
                "additionalProperties": False
            }
        ),

        types.FunctionDeclaration(
            name="estimate_repair_cost",
            description="Calculate total repair expenses.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "parts_cost": {"type": "number"},
                    "labor_cost": {"type": "number"}
                },
                "required": ["parts_cost", "labor_cost"],
                "additionalProperties": False
            }
        ),

        types.FunctionDeclaration(
            name="generate_summary",
            description="Create a short maintenance report summary.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "report_text": {"type": "string"}
                },
                "required": ["report_text"],
                "additionalProperties": False
            }
        )
    ]
)


# 3. Map tool names to Python functions and schemas

AVAILABLE_TOOLS = {
    "calculate_downtime": (
        DowntimeInput,
        calculate_downtime
    ),
    "estimate_repair_cost": (
        RepairInput,
        estimate_repair_cost
    ),
    "generate_summary": (
        SummaryInput,
        generate_summary
    )
}


# 4. Main execution function

def main():

    print("\n===== AI MAINTENANCE TOOL ASSISTANT =====")

    user_input = input("\nEnter your request: ").strip()

    if not user_input:
        print("Please enter a request.")
        return

    # Ask Gemini to select a tool
    response = client.models.generate_content(
        model=MODEL,
        contents=user_input,
        config=types.GenerateContentConfig(
    tools=[tool]
)
    )

    logging.info("MODEL DECISION: %s", response.text or "Function call requested")

    function_calls = response.function_calls

    if not function_calls:
        print("\nGemini response:")
        print(response.text or "No response received.")
        return

    # Process the selected function
    for function_call in function_calls:

        tool_name = function_call.name
        arguments = dict(function_call.args)

        print("\nSelected tool:", tool_name)
        print("Tool arguments:", arguments)

        logging.info("TOOL NAME: %s", tool_name)
        logging.info("TOOL ARGUMENTS: %s", arguments)

        if tool_name not in AVAILABLE_TOOLS:
            raise ValueError("Unknown tool requested by model.")

        schema, function = AVAILABLE_TOOLS[tool_name]

        try:
            # Validate arguments
            validated = schema.model_validate(
                arguments,
                strict=True
            )

            # Execute Python function
            result = function(**validated.model_dump())

            print("\nTool execution result:")
            print(json.dumps(result, indent=4))

            logging.info("TOOL RESULT: %s", result)

        except ValidationError as error:
            result = {"error": "Invalid tool arguments"}

            logging.error("VALIDATION ERROR: %s", error)

            print("\nValidation failed:")
            print(error)

        except (TypeError, ValueError) as error:
            result = {"error": str(error)}

            logging.error("EXECUTION ERROR: %s", error)

            print("\nExecution failed:")
            print(error)

        # Send the function result back to Gemini
        if response.candidates:
            model_content = response.candidates[0].content

            function_response = types.Content(
    role="user",
    parts=[
        types.Part.from_function_response(
            name=tool_name,
            response={"result": result}
        )
    ]
)

            final_response = client.models.generate_content(
                model=MODEL,
                contents=[
                    types.Content(
                        role="user",
                        parts=[types.Part.from_text(text=user_input)]
                    ),
                    model_content,
                    function_response
                ],
                config=types.GenerateContentConfig(
                    tools=[tool],
                    temperature=0
                )
            )

            print("\nFinal Gemini response:")
            print(final_response.text)

            logging.info(
                "FINAL RESPONSE: %s",
                final_response.text
            )


if __name__ == "__main__":
    main()

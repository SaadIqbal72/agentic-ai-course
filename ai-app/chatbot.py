from config import client, MODEL_NAME
from prompts import SYSTEM_PROMPT
from schemas.calculator_schema import tools
from functions.calculator_function import calculate

# Store conversation history
conversation_history = []

# Map each tool name (from the schema) to the real Python function
available_functions = {
    "calculate": calculate,
}


def ask_ai(question):
    # 1. Add user message
    conversation_history.append({
        "role": "user",
        "parts": [{"text": question}],
    })

    while True:
        # 2. Send the conversation and the tools to Gemini
        response = client.models.generate_content(
            model=MODEL_NAME,
            config={
                "system_instruction": SYSTEM_PROMPT,
                "tools": tools,
            },
            contents=conversation_history,
        )

        # 3. Save the AI's message (text or a tool request) in history
        conversation_history.append(response.candidates[0].content)

        # 4. No tool requested: this is the final answer
        if not response.function_calls:
            return response.text

        # 5. Run every tool the AI asked for and send back the results
        result_parts = []
        for call in response.function_calls:
            function = available_functions[call.name]
            result = function(**call.args)
            print(f"[tool] {call.name}({call.args}) -> {result}")

            result_parts.append({
                "function_response": {
                    "name": call.name,
                    "response": {"result": result},
                }
            })

        conversation_history.append({"role": "user", "parts": result_parts})
        # Loop again so Gemini can use the results to answer

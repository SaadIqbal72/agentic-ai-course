# Gemini tool format: a list of tools, each holding "function_declarations"
tools = [
    {
        "function_declarations": [
            {
                "name": "calculate",
                "description": "Perform basic mathematical calculations.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "a": {
                            "type": "number",
                            "description": "First number"
                        },
                        "b": {
                            "type": "number",
                            "description": "Second number"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "add",
                                "subtract",
                                "multiply",
                                "divide"
                            ]
                        }
                    },
                    "required": ["a", "b", "operation"]
                }
            }
        ]
    }
]

import json

from config import (
    CLIENT_MODEL,
    TOP_P,
    TEMPERATURE,
    OLLAMA_HOST
)

from src.client.OllamaClient import OllamaClient
from src.tools.available_tools import get_functions_db_map, get_tools_db


# Agent configuration
_AGENT_NAME = "Jarvis"
_AGENT_DESCRIPTION = "Jarvis is a personal assistant."
_AGENT_WORKSPACE = "./ws"
_AGENT_MAX_ITER = 8


class Jarvis:

    __tools_db = get_tools_db()
    __functions_db_map = get_functions_db_map()

    def __init__(self):
        self.name = _AGENT_NAME
        self.description = _AGENT_DESCRIPTION
        self.workspace = _AGENT_WORKSPACE

        self.conversation_history = []

        self.client = OllamaClient(
            client_host=OLLAMA_HOST,
            client_model=CLIENT_MODEL,
            top_p=TOP_P,
            temperature=TEMPERATURE,
        )

    def jarvis_chat(self, message: str):
        if not self.conversation_history:
            self.conversation_history.append(
                {"role": "system", "content": "You are Jarvis, a personal assistant."}
            )

        self.conversation_history.append({"role": "user", "content": message})
        messages = list(self.conversation_history)

        _response = None

        for iteration in range(_AGENT_MAX_ITER):
            res = self.client.tool_calls(
                messages=messages,
                tools=self.__tools_db
            )

            print(f"[DEBUG] iter={iteration} | tool_calls={res.tool_calls} | content={res.content}")

            tool_calls = res.tool_calls

            if not tool_calls:
                _response = res.content
                break

            # Appendi la risposta originale del modello con gli oggetti Pydantic originali
            messages.append({
                "role": "assistant",
                "content": res.content or "",
                "tool_calls": res.tool_calls
            })

            for tool_call in tool_calls:
                f_name = tool_call.function.name
                f_args = tool_call.function.arguments

                print(f"Calling function: {f_name} with args: {f_args}")

                f_to_call = self.__functions_db_map.get(f_name)

                if f_to_call:
                    try:
                        result = f_to_call(**f_args)
                        messages.append({
                            "role": "tool",
                            "name": f_name,
                            "content": self._format_tool_result(result)
                        })
                    except Exception as e:
                        messages.append({
                            "role": "tool",
                            "name": f_name,
                            "content": f"Error: {str(e)}"
                        })
                else:
                    messages.append({
                        "role": "tool",
                        "name": f_name,
                        "content": f"Function '{f_name}' not found"
                    })

        self.conversation_history.append({"role": "assistant", "content": _response})

        return _response

    def _format_tool_result(self, r) -> str:
        if isinstance(r, (list, dict)):
            return json.dumps(r, ensure_ascii=False, indent=2)
        return str(r)

    def __repr__(self):
        return f"Jarvis(name='{self.name}', description='{self.description}', workspace='{self.workspace}')"

    def __str__(self):
        return f"{self.name} - {self.description}"
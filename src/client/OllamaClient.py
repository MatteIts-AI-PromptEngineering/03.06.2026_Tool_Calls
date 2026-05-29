from ollama import Client

class OllamaClient:
    def __init__(
            self,
            client_host: str,
            client_model: str,
            top_p: float | int,
            temperature: float | int,
    ):
        self.host = client_host
        self.client_model = client_model
        self.top_p = top_p
        self.temperature = temperature


        self.client = Client(host=self.host)

    def chat(self, messages: list[dict]):
        res = self.client.chat(
            model=self.client_model,
            messages=messages,
            options={
                "top_p": self.top_p,
                "temperature": self.temperature
            }
        )

        return res.message.content


    # TODO: verify that tools are inside the dict

    def tool_calls(self, messages: list[dict], tools: list[dict]):
        res = self.client.chat(
            model=self.client_model,
            messages=messages,
            options={
                "top_p": self.top_p,
                "temperature": self.temperature,
                "tools": tools
            }
        )

        return res.message.content

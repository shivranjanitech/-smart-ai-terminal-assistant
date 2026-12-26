class Assistant:

    def __init__(self, name: str):
        self.name = name

    def welcome(self) -> None:
        print(f"Hello! I am {self.name}")

    def respond(self, question: str) -> str:
        return f"You asked: {question}"
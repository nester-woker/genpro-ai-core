class Agent:
    """
    Главное ядро GenPro AI.
    """

    def __init__(self, name: str):
        self.name = name

    def greet(self):
        return f"Привет! Я {self.name}."
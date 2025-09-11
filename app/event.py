from datetime import datetime

class Event:
    def __init__(self, name: str, date: str):
        if not isinstance(name, str) or not isinstance(date, str):
            raise TypeError("name y date deben ser cadenas de texto")
        if name.strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        if "-" not in date:
            raise ValueError("La fecha debe estar en formato YYYY-MM-DD")

        self.name = name
        self.date = date

    def is_future_event(self) -> bool:
        """Devuelve True si el evento es en el futuro"""
        event_date = datetime.strptime(self.date, "%Y-%m-%d").date()
        return event_date > datetime.now().date()

    def __repr__(self):
        return f"<Event {self.name} en {self.date}>"

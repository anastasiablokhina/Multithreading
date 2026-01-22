import time


class Task:
    """Класс задачи"""
    
    def __init__(self, name: str, duration: float):
        """
        Args:
            name: Название задачи
            duration: Длительность выполнения в секундах
        """
        self.name = name
        self.duration = duration
    
    def __call__(self):
        """Выполнение задачи"""
        time.sleep(self.duration)
    
    def finished(self):
        """Вызывается при завершении задачи"""
        print(f"Задача '{self.name}' завершена")

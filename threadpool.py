from concurrent.futures import ThreadPoolExecutor
from task import Task
import threading


class ThreadPool:
    def __init__(self, workers=4):
        self.executor = ThreadPoolExecutor(
            max_workers=workers,
            initializer=lambda: print(f"Поток создан: {threading.get_ident()}")
        )
    
    def submit(self, task: Task):
        """Отправляет задачу на выполнение"""
        def wrapper():
            thread_id = threading.get_ident()
            print(f"Задача '{task.name}' запущена на потоке {thread_id}")
            task()
            task.finished()
        
        return self.executor.submit(wrapper)
    
    def shutdown(self):
        # Ждем завершения всех задач
        self.executor.shutdown(wait=True)
        print("Все потоки завершены")

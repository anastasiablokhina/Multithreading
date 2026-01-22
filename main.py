from task import Task
from threadpool import ThreadPool

if __name__ == "__main__":
    print("Создаем пул на 4 потока")
    pool = ThreadPool(workers=4)
    
    # Создаем задачи
    tasks = [
        Task("Обработка данных", 2.5),
        Task("Генерация отчета", 1.8),
        Task("Загрузка файлов", 3.0),
        Task("Отправка email", 1.2),
        Task("Анализ логов", 2.0),
        Task("Резервное копирование", 2.8),
    ]
    
    print(f"\nЗапускаем {len(tasks)} задач...\n")
    for task in tasks:
        pool.submit(task)
    
    pool.shutdown()
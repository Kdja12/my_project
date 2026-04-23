Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> tasks = []
... 
... def add_task(task):
...     tasks.append({"task": task, "done": False})
... 
... def list_tasks():
...     for i, t in enumerate(tasks, start=1):
...         status = "✔" if t["done"] else "✖"
...         print(f"{i}. {t['task']} [{status}]")
... 
... def mark_done(index):
...     if 0 < index <= len(tasks):
...         tasks[index-1]["done"] = True
... 
... def delete_task(index):
...     if 0 < index <= len(tasks):
...         tasks.pop(index-1)
... 
... def menu():
...     while True:
...         print("\n1. Добавить задачу\n2. Список задач\n3. Отметить выполненной\n4. Удалить задачу\n5. Выход")
...         choice = input("Выберите действие: ")
...         if choice == "1":
...             add_task(input("Введите задачу: "))
...         elif choice == "2":
...             list_tasks()
...         elif choice == "3":
...             mark_done(int(input("Номер задачи: ")))
...         elif choice == "4":
...             delete_task(int(input("Номер задачи: ")))
...         elif choice == "5":
...             break
...         else:
...             print("Некорректный выбор")
... 
... if __name__ == "__main__":

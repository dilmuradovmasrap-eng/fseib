# todo.py
tasks = []

while True:
    print("\n1. Добавить задачу\n2. Показать задачи\n3. Выход")
    choice = input("Выберите действие: ")
    if choice == "1":
        task = input("Введите задачу: ")
        tasks.append(task)
        print("Задача добавлена!")
    elif choice == "2":
        print("Ваши задачи:")
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
    elif choice == "3":
        break
    else:
        print("Неверный выбор")

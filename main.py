import json
from pathlib import Path


TASKS_FILE = Path(__file__).parent / "tasks.json"


def load_tasks():
    """Загружает список задач из файла tasks.json."""
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        # Если файл поврежден или пустой, начинаем с пустого списка.
        return []


def save_tasks(tasks):
    """Сохраняет список задач в файл tasks.json."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def get_next_id(tasks):
    """Возвращает следующий id для новой задачи."""
    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


def add_task(tasks):
    """Добавляет новую задачу."""
    title = input("Введите название задачи: ").strip()

    if not title:
        print("Название задачи не может быть пустым.")
        return

    task = {
        "id": get_next_id(tasks),
        "title": title,
        "completed": False,
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Задача добавлена.")


def show_tasks(tasks):
    """Показывает список всех задач."""
    if not tasks:
        print("Список задач пуст.")
        return

    print("\nСписок задач:")
    for task in tasks:
        status = "выполнена" if task["completed"] else "не выполнена"
        print(f'{task["id"]}. {task["title"]} - {status}')


def find_task_by_id(tasks, task_id):
    """Ищет задачу по id."""
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


def mark_task_completed(tasks):
    """Отмечает задачу как выполненную."""
    show_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Введите id задачи: "))
    except ValueError:
        print("Id должен быть числом.")
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Задача с таким id не найдена.")
        return

    task["completed"] = True
    save_tasks(tasks)
    print("Задача отмечена как выполненная.")


def delete_task(tasks):
    """Удаляет задачу по id."""
    show_tasks(tasks)

    if not tasks:
        return

    try:
        task_id = int(input("Введите id задачи: "))
    except ValueError:
        print("Id должен быть числом.")
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Задача с таким id не найдена.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Задача удалена.")


def show_menu():
    """Показывает главное меню программы."""
    print("\nКонсольный менеджер задач")
    print("1. Добавить задачу")
    print("2. Посмотреть список задач")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Выйти")


def main():
    """Запускает программу."""
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_task_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Программа завершена.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()

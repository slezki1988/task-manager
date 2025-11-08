from src.enums import Category, Priority, Status
from src.task_manager import TaskManager

class Cli:
    def __init__(self, manager: TaskManager):
        
        while True:
            try:
                choice = int(input("\nВыберите действие:\n"
                                "1 - Показать все задачи\n"
                                "2 - Добавить задачу\n"
                                "3 - Сменить статус задачи на выполнено\n"
                                "4 - Удалить задачу\n"
                                "5 - Фильтрация задач\n"
                                "6 - Найти задачу\n"
                                "7 - Закрыть программу\n"
                                ">>> "))
            except ValueError:
                print("Введите число от 1 до 5")
                continue

            if choice == 1:
                manager.list_tasks()

            elif choice == 2:
                name = input("Введите название задачи: \n>>>> ")
                description = input("Введите описание задачи: \n>>>> ")
                deadline = input("Введите сроки выполнения задачи: \n>>>> ")

                while True:
                    priority = input("Введите приоритет задачи(low, medium, high): \n>>>> ")
                    if priority != "low" and priority != "medium" and priority != "high":
                        print("Приоритет может принимать лишь одно из значений (low, medium или high)")
                    else: break

                while True:
                    category = input("Введите категорию задачи(work, personal, hobby): \n>>>> ")
                    if category != "work" and category != "personal" and category != "hobby":
                        print("Категория может принимать лишь одно из значений (work, personal или hobby)")
                    else: break
                manager.add_task(name, description, deadline, priority, category)
                
            elif choice == 3:
                manager.list_tasks()
                id = input("Введите номер задачи, статус которой нужно изменить на 'выполнено' \n>>>> ")
                if 0 < int(id) < len(manager.tasks):
                    manager.done_status(int(id)-1)
                else:
                    print("Номер задачи выбран неверно")

            elif choice == 4:
                manager.list_tasks()
                id = input("Введите номер задачи,которую нужно удалить  \n>>>> ")
                if 0 < int(id) < len(manager.tasks):
                    manager.delete_task(int(id)-1)
                else:
                    print("Номер задачи выбран неверно")

            elif choice == 5:
                manager.list_tasks()
                while True:
                    input_type = input("Выберете, по какому параметру будет отфильтрован список задач (Category, Priority, Status)\n>>>> ")
                    
                    if input_type == "Category":
                        while True:
                            input_value = input("Выберете значение, по которому будет отфильтрован список задач (work, personal, hobby)\n>>>> ")
                            for category in Category:
                                if category.value == input_value:
                                    filter_type = category 
                                    break
                            else:
                                print("Категория может принимать лишь одно из значений (work, personal или hobby)") 
                                continue
                            break 
                        break                          
                    elif input_type == "Priority":
                        while True:
                            input_value = input("Выберете значение, по которому будет отфильтрован список задач (low, medium, high)\n>>>> ")
                            for priority in Priority:
                                if priority.value == input_value:
                                    filter_type = priority 
                                    break
                            else:
                                print("Приоритет может принимать лишь одно из значений (low, medium или high)") 
                                continue
                            break
                        break
                    elif input_type == "Status":
                        while True:
                            input_value = input("Выберете значение, по которому будет отфильтрован список задач (to_do, done)\n>>>> ")
                            for status in Status:
                                if status.value == input_value:
                                    filter_type = status 
                                    break
                            else:
                                print("Приоритет может принимать лишь одно из значений (to_do или done)")
                                continue 
                            break
                        break
                    else:
                        print("Параметр может принимать лишь одно из значений (Category, Priority или Status)")
                
                manager.filter_tasks(filter_type)

            elif choice == 6:
                manager.list_tasks()
                name = input("Введите название задачи,которую нужно найти  \n>>>> ")
                manager.find_task(name)

            elif choice == 7:
                break
            
            else:
                print("Ошибка! Введите число от 1 до 7")
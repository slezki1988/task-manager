from src.enums import Category, Priority, Status
from src.storage import Storage
from src.task import Task
from typing import List

class TaskManager:
    def __init__(self, data: Storage):
        new_tasks = [Task.from_dict(temp_dict) for temp_dict in data.from_JSON()]
        self.tasks : List[Task] = [] if not new_tasks else new_tasks
        self.storage = data

    def save_tasks(self):
        data = [task.to_dict() for task in self.tasks]
        self.storage.to_JSON(data)

    def add_task(self, name, description, deadline, priority, category):
        new_task = Task(name, description, deadline, Priority(priority).value, Category(category).value)
        self.tasks.append(new_task)
        self.save_tasks()

    def delete_task(self, id):
        del self.tasks[id]
        self.save_tasks()
        
    def find_task(self, id):
        if id >= 0 and id < len(self.tasks):
            return self.tasks[id]
        else:
            print("Неверно выбран номер задачи!")
            return None
        
    def done_status(self, id):
        if id >= 0 and id < len(self.tasks):
            self.tasks[id].status = Status.DONE.value
            self.save_tasks()
        else:
            print("Неверно выбран номер задачи!")
            return None
        
    def list_tasks(self):
        for i, temp_task in enumerate(self.tasks):
            print(f"{i+1}. {temp_task}")
    
    def filter_tasks(self, filter_type):
        result = None
        
        if isinstance(filter_type, Category):
            result = [temp_task for temp_task in self.tasks if temp_task.category == filter_type.value] 
        
        elif isinstance(filter_type, Priority):
            result = [temp_task for temp_task in self.tasks if temp_task.priority == filter_type.value]

        elif isinstance(filter_type, Status):
            result = [temp_task for temp_task in self.tasks if temp_task.status == filter_type.value]

        if result:
            for task in result:
                print(task)


    def find_task(self, value):
        flag = True
        for temp_task in self.tasks:
            if temp_task.name == value:
                print(temp_task)
                flag = False    
        if flag:
            print("Задача не найдена")
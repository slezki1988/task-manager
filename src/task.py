
class Task:
    def __init__(self, name, description, deadline, priority, category, status = "to_do"):
        self.name = name
        self.description = description
        self.deadline = deadline
        self.priority = priority
        self.category = category
        self.status = status

    def __str__(self):
        temp_dict = self.to_dict()
        return f"{temp_dict['name']}. {temp_dict['description']}. Срок исполнения {temp_dict['deadline']}. Приоритет {temp_dict['priority']}. Категория {temp_dict['category']}. Статус {temp_dict['status']}"
    
    def to_dict(self):
        return {
            "name" : self.name,
            "description" : self.description,
            "deadline" : self.deadline,
            "priority" : self.priority,
            "category" : self.category,
            "status" : self.status
        }
    
    def from_dict(outside_dict):
        return Task(outside_dict["name"], outside_dict["description"], outside_dict["deadline"], outside_dict["priority"], outside_dict["category"], outside_dict["status"])



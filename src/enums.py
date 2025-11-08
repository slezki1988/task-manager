from enum import Enum

class Category(Enum):
    WORK = "work"
    PERSONAL = "personal"
    HOBBY = "hobby"

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Status(Enum):
    TODO = "to_do"
    DONE = "done"

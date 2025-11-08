from src.cli import Cli
from src.task_manager import TaskManager
from src.storage import Storage

def main():
    filepath = "data.json"
    new_storage = Storage(filepath)
    manager = TaskManager(new_storage)
    new_cli = Cli(manager)


if __name__ == "__main__":
    main()
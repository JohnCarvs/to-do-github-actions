class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        self.tasks.remove(task)

    def has_task(self, task):
        return task in self.tasks

    def count_tasks(self):
        return len(self.tasks)
class Todo:
    def __init__(self):
        self.todo_list = []

    def add_task(self, task):
        self.todo_list.append(task)

    def display_tasks(self):
        for index, task in enumerate(self.todo_list, start=1):
            print(f"{index}. {task}")

    def save_to_file(self, filename="todo_list.txt"):
        with open(filename, "w") as file:
            for index, task in enumerate(self.todo_list, start=1):
                file.write(f"{index}. {task}\n")

    def load_from_file(self, filename="todo_list.txt"):
        try:
            with open(filename, "r") as file:
                self.todo_list = [line.strip().split(". ", 1)[1] for line in file]
        except FileNotFoundError:
            print("No existing todo list found. Starting a new one.")
if __name__ == "__main__":
    todo = Todo()
    todo.load_from_file()

    while True:
        task = input("Enter a task (or 'exit' to quit): ")
        if task.lower() == 'exit':
            break
        todo.add_task(task)

    print("\nYour Todo List:")
    todo.display_tasks()
    todo.save_to_file()
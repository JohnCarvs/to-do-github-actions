from todo import TodoList

def test_add_task():
    todo = TodoList()
    todo.add_task("Estudar GitHub Actions")
    assert todo.has_task("Estudar GitHub Actions")

def test_remove_task():
    todo = TodoList()
    todo.add_task("Estudar")
    todo.remove_task("Estudar")
    assert not todo.has_task("Estudar")

def test_count_empty():
    todo = TodoList()
    assert todo.count_tasks() == 0

def test_count_multiple_tasks():
    todo = TodoList()
    todo.add_task("Tarefa 1")
    todo.add_task("Tarefa 2")
    todo.add_task("Tarefa 3")
    assert todo.count_tasks() == 3

def test_has_nonexistent_task():
    todo = TodoList()
    assert not todo.has_task("Inexistente")

def test_remove_nonexistent_task():
    todo = TodoList()

    try:
        todo.remove_task("Inexistente")
        assert False
    except ValueError:
        assert True
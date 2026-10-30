"""Unit tests for todo.py. Run with: pytest"""

import todo


def use_temp_file(monkeypatch, tmp_path):
    """Point the app at a temporary file so real data is never touched."""
    path = tmp_path / "todo_data.json"
    monkeypatch.setattr(todo, "DATA_FILE", path)
    return path


def fake_input(monkeypatch, answer):
    monkeypatch.setattr("builtins.input", lambda _prompt="": answer)


def test_load_tasks_returns_empty_list_when_no_file(monkeypatch, tmp_path):
    use_temp_file(monkeypatch, tmp_path)
    assert todo.load_tasks() == []


def test_save_then_load_returns_same_tasks(monkeypatch, tmp_path):
    use_temp_file(monkeypatch, tmp_path)
    tasks = [{"title": "Learn pytest", "done": False}]
    todo.save_tasks(tasks)
    assert todo.load_tasks() == tasks


def test_load_tasks_handles_corrupt_file(monkeypatch, tmp_path):
    path = use_temp_file(monkeypatch, tmp_path)
    path.write_text("this is not json")
    assert todo.load_tasks() == []


def test_ask_task_index_accepts_valid_number(monkeypatch):
    fake_input(monkeypatch, "2")
    tasks = [{}, {}, {}]
    assert todo.ask_task_index(tasks) == 1


def test_ask_task_index_rejects_text(monkeypatch):
    fake_input(monkeypatch, "abc")
    assert todo.ask_task_index([{}]) is None


def test_ask_task_index_rejects_out_of_range(monkeypatch):
    fake_input(monkeypatch, "5")
    assert todo.ask_task_index([{}, {}]) is None

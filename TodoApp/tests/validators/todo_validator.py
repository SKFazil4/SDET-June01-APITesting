def validate_single_todo_response(todo: dict):

    assert isinstance(todo, dict)

    required_fields = ["id", "todo", "completed", "userId"]

    for field in required_fields:
        assert field in todo, f"Missing field: {field}"

    assert isinstance(todo["id"], int)
    assert isinstance(todo["todo"], str)
    assert isinstance(todo["completed"], bool)
    assert isinstance(todo["userId"], int)

    assert len(todo["todo"]) > 0


def validate_get_all_todos_response(response_json: dict):

    assert isinstance(response_json, dict)

    assert "todos" in response_json
    assert "total" in response_json
    assert "skip" in response_json
    assert "limit" in response_json

    assert isinstance(response_json["todos"], list)
    assert isinstance(response_json["total"], int)
    assert isinstance(response_json["skip"], int)
    assert isinstance(response_json["limit"], int)

    todos = response_json["todos"]

    assert len(todos) > 0

    for todo in todos:
        validate_single_todo_response(todo)


def validate_random_todo_response(response_json: dict):

    validate_single_todo_response(response_json)


def validate_todos_by_user_response(response_json: dict, user_id: int):

    assert isinstance(response_json, dict)
    assert "todos" in response_json

    todos = response_json["todos"]

    assert isinstance(todos, list)

    for todo in todos:
        validate_single_todo_response(todo)
        assert todo["userId"] == user_id


def validate_add_todo_response(response_json: dict, request_payload: dict):

    assert "id" in response_json
    assert isinstance(response_json["id"], int)
    assert response_json["id"] > 0

    assert response_json["todo"] == request_payload["todo"]
    assert response_json["completed"] == request_payload["completed"]
    assert response_json["userId"] == request_payload["userId"]

    assert isinstance(response_json["todo"], str)
    assert isinstance(response_json["completed"], bool)
    assert isinstance(response_json["userId"], int)


def validate_update_todo_response(response_json: dict, todo_id: int, request_payload: dict):

    assert response_json["id"] == todo_id

    for key, value in request_payload.items():
        assert key in response_json
        assert response_json[key] == value

    assert isinstance(response_json["todo"], str)
    assert isinstance(response_json["completed"], bool)
    assert isinstance(response_json["userId"], int)


def validate_delete_todo_response(response_json: dict):

    assert isinstance(response_json, dict)

    assert "isDeleted" in response_json
    assert "deletedOn" in response_json

    assert isinstance(response_json["isDeleted"], bool)
    assert response_json["isDeleted"] is True

    assert isinstance(response_json["deletedOn"], str)

    assert "T" in response_json["deletedOn"]
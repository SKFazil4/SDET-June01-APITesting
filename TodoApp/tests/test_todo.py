import pytest
from tests.api.todo_api import *
from tests.validators.todo_validator import *


class TestTodosAPI:

    def test_get_all_todos(self):
        response = get_all_todos(limit=30, skip=0)

        assert response.status_code == 200
        validate_get_all_todos_response(response.json())


    def test_get_single_todo(self):
        response = get_single_todo(todo_id=1)

        assert response.status_code == 200
        validate_single_todo_response(response.json())


    def test_get_random_todo(self):
        response = get_random_todo()

        assert response.status_code == 200
        validate_random_todo_response(response.json())


    def test_get_random_todo_with_limit(self):
        response = get_random_todo(limit=5)

        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) <= 5

        for todo in data:
            validate_single_todo_response(todo)


    def test_get_todos_by_user_id(self):
        user_id = 5

        response = get_todos_by_user_id(user_id=user_id)

        assert response.status_code == 200
        validate_todos_by_user_response(
            response_json=response.json(),
            user_id=user_id
        )


    def test_add_new_todo(self):
        payload = {
            "todo": "Learn API automation with DummyJSON",
            "completed": False,
            "userId": 5
        }

        response = add_new_todo(
            todo=payload["todo"],
            completed=payload["completed"],
            user_id=payload["userId"]
        )

        assert response.status_code == 201
        validate_add_todo_response(
            response_json=response.json(),
            request_payload=payload
        )


    def test_update_todo_put(self):
        todo_id = 1

        payload = {
            "todo": "Updated todo using PUT",
            "completed": True,
            "userId": 3
        }

        response = update_todo_put(
            todo_id=todo_id,
            update_fields=payload
        )

        assert response.status_code == 200
        validate_update_todo_response(
            response_json=response.json(),
            todo_id=todo_id,
            request_payload=payload
        )


    def test_update_todo_patch(self):
        todo_id = 2

        payload = {
            "completed": True
        }

        response = update_todo_patch(
            todo_id=todo_id,
            update_fields=payload
        )

        assert response.status_code == 200
        validate_update_todo_response(
            response_json=response.json(),
            todo_id=todo_id,
            request_payload=payload
        )


    def test_delete_todo(self):
        todo_id = 1

        response = delete_todo(todo_id=todo_id)

        assert response.status_code == 200
        validate_delete_todo_response(response.json())
from tests.utils.api_client import *
from tests.payloads.todo_payload import *


def get_all_todos(limit=None, skip=None):
    params = {}

    if limit is not None:
        params["limit"] = limit
    if skip is not None:
        params["skip"] = skip

    response = send_get_request(
        endpoint="/todos",
        params=params
    )

    return response


def get_single_todo(todo_id):
    response = send_get_request(
        endpoint=f"/todos/{todo_id}"
    )
    return response


def get_random_todo(limit=None):
    endpoint = "/todos/random"

    if limit is not None:
        endpoint = f"/todos/random/{limit}"

    response = send_get_request(
        endpoint=endpoint
    )

    return response


def get_todos_by_user_id(user_id):
    response = send_get_request(
        endpoint=f"/todos/user/{user_id}"
    )
    return response


def add_new_todo(todo, completed, user_id):

    payload = create_todo_payload(
        todo=todo,
        completed=completed,
        user_id=user_id
    )

    headers = {
        "Content-Type": "application/json"
    }

    response = send_post_request(
        endpoint="/todos/add",
        payload=payload,
        headers=headers
    )

    return response


def update_todo_put(todo_id, update_fields):

    headers = {
        "Content-Type": "application/json"
    }

    response = send_put_request(
        endpoint=f"/todos/{todo_id}",
        payload=update_fields,
        headers=headers
    )

    return response


def update_todo_patch(todo_id, update_fields):

    headers = {
        "Content-Type": "application/json"
    }

    response = send_patch_request(
        endpoint=f"/todos/{todo_id}",
        payload=update_fields,
        headers=headers
    )

    return response


def delete_todo(todo_id):

    response = send_delete_request(
        endpoint=f"/todos/{todo_id}"
    )

    return response
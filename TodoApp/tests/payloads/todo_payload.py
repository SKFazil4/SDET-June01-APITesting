def create_todo_payload(todo, completed, user_id):

    payload = {
        "todo": todo,
        "completed": completed,
        "userId": user_id
    }

    return payload


def update_todo_payload(todo=None, completed=None, user_id=None):

    payload = {}

    if todo is not None:
        payload["todo"] = todo

    if completed is not None:
        payload["completed"] = completed

    if user_id is not None:
        payload["userId"] = user_id

    return payload
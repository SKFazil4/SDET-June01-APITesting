import requests


BASE_URL = "https://dummyjson.com"


def send_get_request(endpoint:str, params=None, headers=None):
    url = f"{BASE_URL}{endpoint}"

    response = requests.get(
        url=url,
        params=params,
        headers=headers
    )

    return response


def send_post_request(endpoint:str, payload=None, headers=None):

    url = f"{BASE_URL}{endpoint}"

    response = requests.post(
        url=url,
        json=payload,
        headers=headers
    )

    return response

def send_put_request(endpoint, payload=None, headers=None):
    url = f"{BASE_URL}{endpoint}"

    response = requests.put(
        url=url,
        json=payload,
        headers=headers
    )

    return response

def send_patch_request(endpoint, payload=None, headers=None):

    url = f"{BASE_URL}{endpoint}"

    response = requests.patch(
        url=url,
        json=payload,
        headers=headers
    )

    return response

def send_delete_request(endpoint, headers=None):
    url = f"{BASE_URL}{endpoint}"

    response = requests.delete(
        url=url,
        headers=headers
    )

    return response
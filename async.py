import requests

async def get_users():
    url = "https://jsonplaceholder.typicode.com/users"
    response = await requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data

print(get_users())
import requests

while True:
    username = input("Enter the username:")
    if username.lower() == "exit":
        break
    else:
        resp = requests.get(f"https://api.github.com/users/{username}")
        data = resp.json()
        print(f"Name: {data.get('name','N/A')}")
        print(f"Public Repos: {data.get('public_repos','N/A')}")
        
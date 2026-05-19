# Задача 10.1. Топ-репо користувача GitHub.
# Зробіть GET-запит на GitHub API і виведіть топ-5 репо за кількістю зірок.

import requests

def top_repos(username, n=5):
    r = requests.get(f"https://api.github.com/users/{username}/repos", params={"per_page": 100})
    repos = sorted(r.json(), key=lambda x: x["stargazers_count"], reverse=True)
    for i, repo in enumerate(repos[:n], 1):
        print(f"{i}. {repo['name']} ({repo['stargazers_count']} ⭐)")

top_repos("torvalds")

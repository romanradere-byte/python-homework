# Задача 10.2. Пагінація.
# GitHub видає max 30 репо за запит. Витягніть усі репо, проходячи сторінку
# за сторінкою, доки не отримаєте порожній список.

import requests

def all_repos(username):
    repos = []
    page = 1
    while True:
        r = requests.get(
            f"https://api.github.com/users/{username}/repos",
            params={"page": page, "per_page": 30}
        ).json()
        if not r:
            break
        repos += r
        page += 1
    return repos

repos = all_repos("torvalds")
print(f"total: {len(repos)}")

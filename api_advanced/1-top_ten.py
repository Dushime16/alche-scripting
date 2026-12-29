#!/usr/bin/python3
"""
Queries the Reddit API and prints the titles of the
first 10 hot posts for a given subreddit.
"""
import requests


def top_ten(subreddit):
    """Print the titles of the first 10 hot posts for a subreddit."""
    base_url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)

    headers = {
        "User-Agent": "alche-api-advanced/1.0"
    }
    params = {
        "limit": 10
    }

    response = requests.get(
        base_url,
        headers=headers,
        params=params,
        allow_redirects=False
    )
    if response.status_code != 200:
        print(None)
        return
    try:
        children = response.json()["data"]["children"]
        if not children:
            print(None)
            return
        for post in children[:10]:
            print(post["data"]["title"])
    except (KeyError, ValueError, TypeError):
        print(None)

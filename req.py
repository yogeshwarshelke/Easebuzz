# Task 1: API Automation Using Requests 
# Use the public API https://jsonplaceholder.typicode.com/posts
# Write a Python script to:
# Fetch all posts.
# Validate that the response status code is 200.
# Verify each post contains the keys: userId, id, title, body.
# Save the first 5 posts into a local JSON file.

import requests
import json

def fetch_posts(url):
    try:
        response = requests.get(url)

        # 1. Validate status code
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"

        posts = response.json()

        # 2. Validate keys in each post
        required_keys = {"userId", "id", "title", "body"}

        for post in posts:
            assert required_keys <= post.keys(), "Missing keys in post"
        
        # 3. Save first 5 posts to JSON file
        first_five_posts = posts[:5]

        with open("first_5_posts.json", "w") as file:
            json.dump(first_five_posts, file, indent=4)

        print("First 5 posts saved to 'first_5_posts.json'")

    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    # API URL
    url = "https://jsonplaceholder.typicode.com/posts"
    fetch_posts(url)
# Task 2 : Pytest Test Suite
# Create a Pytest test suite for the API in Section A.
# Cover:
# Response time < 2 seconds
# Schema validation (use pydantic or jsonschema)
# Parameterized test: Validate multiple endpoints (e.g., /posts, /comments, /users).
# Ensure the suite can be executed with pytest -v.

import requests
import pytest
import time
from jsonschema import validate
from jsonschemas import POST_SCHEMA, USER_SCHEMA, COMMENT_SCHEMA

BASE_URL = "https://jsonplaceholder.typicode.com"

# Parameterized endpoints with respective schemas
@pytest.mark.parametrize("endpoint, schema", [("/posts", POST_SCHEMA), ("/users", USER_SCHEMA), ("/comments", COMMENT_SCHEMA),])
def test_api_endpoints(endpoint, schema):
    start_time = time.time()
    response = requests.get(BASE_URL + endpoint)
    response_time = time.time() - start_time
    assert response.status_code == 200

    # 2. Response Time Check (< 2 seconds)
    assert response_time < 2, f"Response time is too high: {response_time}"

    data = response.json()

    for item in data[:5]:
        validate(instance=item, schema=schema)
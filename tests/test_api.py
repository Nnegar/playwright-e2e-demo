import pytest


@pytest.fixture
def api_context(playwright):
    base_url="https://jsonplaceholder.typicode.com"
    api_context = playwright.request.new_context(base_url=base_url)
    yield api_context
    api_context.dispose()
    
    
def test_comments_pagination(api_context):
    resp = api_context.get("/comments?_page=2&_limit=10")
    assert resp.ok
    data = resp.json()
    assert len(data) == 10
    resp_comment_ids = [comment["id"] for comment in data]
    expected_comment_ids = list(range(11,21))
    assert resp_comment_ids == expected_comment_ids
    assert resp.headers["x-total-count"] == "500"
    


    
    
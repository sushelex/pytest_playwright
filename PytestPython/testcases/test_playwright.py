from playwright.sync_api import Page

def test_first_example(page:Page):
    page.goto("https://way2automation.com")
    page.set_viewport_size({"height":1920, "width":1080})
    title = page.title()
    assert "Way" in title
    page.wait_for_timeout(3000)
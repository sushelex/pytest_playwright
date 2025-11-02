import os.path
import re

from playwright.async_api import expect
from pytest_playwright.pytest_playwright import browser


def test_app_automation(playwright):
    print("web app automation")
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://localhost:4200/pages/iot-dashboard")
    page.locator("ngx-header").get_by_role("link").first.click()
    page.locator("ngx-header").get_by_role("link").first.click()
    page.get_by_role("link", name="Forms").click()
    page.get_by_role("link", name="Form Layouts").click()
    page.get_by_role("textbox", name="Jane Doe").click()
    page.get_by_role("textbox", name="Jane Doe").fill("sushil")
    page.get_by_role("textbox", name="Jane Doe").press("Tab")
    page.locator("form").filter(has_text="Remember meSubmit").get_by_placeholder("Email").fill("sushelex@gmail.com")
    page.locator("form").filter(has_text="Remember meSubmit").locator("span").first.click()
    page.locator("form").filter(has_text="Remember meSubmit").get_by_role("button").click()
    page.get_by_role("textbox", name="Email address").click()
    page.get_by_role("textbox", name="First Name").click()
    page.get_by_role("textbox", name="First Name").fill("sushil")
    page.get_by_role("textbox", name="First Name").press("Tab")
    page.get_by_role("textbox", name="Last Name").fill("gupta")
    page.get_by_role("textbox", name="Last Name").press("Tab")
    page.locator("#inputEmail").fill("sushelex@gmailcom")
    page.locator("#inputEmail").press("Tab")
    page.get_by_role("textbox", name="Website").fill("wwwhtml.com")
    page.get_by_role("link", name="Modal & Overlays").click()
    page.get_by_role("link", name="Datepicker").click()
    page.get_by_role("textbox", name="Form Picker").click()
    page.get_by_text("19", exact=True).click()
    page.get_by_role("textbox", name="Range Picker").click()
    page.get_by_text("21", exact=True).click()

def test2():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    print(root_dir)

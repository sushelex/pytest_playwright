


def test_flow1(page):
    page.goto('https://www.orangetravels.in/#/')
    page.locator('.btn-default').click()
    page.get_by_placeholder('Source').fill("Hyderabad")
    page.locator('#FromCity-option-0').click()
    page.get_by_placeholder('Destination').fill('Nagpur')
    page.locator('#ToCity-option-0').click()
    page.locator('.today.day').click()
    page.get_by_role('button', name='Search Bus').click()
    page.wait_for_timeout(5000)


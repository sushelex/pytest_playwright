import logOperation
from testcases.logOperation import LogOperation


def test_logging(page):
    page.goto("https://www.google.com")
    logger = LogOperation.logger()
    logger.info("this in sushil")
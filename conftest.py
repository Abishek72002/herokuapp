import os
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.edge.options import Options
from utilities.readProperties import ReadConfig


@pytest.fixture()
def setup():
    chrome_options = Options()

    chrome_options.add_argument("--incognito")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get(ReadConfig.get_url())
    yield driver
    driver.quit()

# @pytest.fixture()
# def setup():
#     edge_options = Options()
#
#     # The primary flag to disable profile-based alerts and saved credentials
#     edge_options.add_argument("--inprivate")
#
#     # These additional flags ensure the "Automation" header doesn't
#     # trigger security popups while in incognito
#     edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])
#     edge_options.add_experimental_option("useAutomationExtension", False)
#     driver = webdriver.Chrome(options=edge_options)
#     driver.maximize_window()
#     driver.get(ReadConfig.get_url())
#     yield driver
#     driver.quit()

# This block of code is to take a screenshot.
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("setup") or item.funcargs.get("setup_class")
        if driver:
            project_root = os.path.dirname(os.path.abspath(__file__))
            screenshots_dir = os.path.join(project_root, "Screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshots_dir, f"{item.name}.png")
            driver.get_screenshot_as_file(screenshot_path)


@pytest.fixture(scope="class")
def setup_class():
    chrome_options = Options()

    chrome_options.add_argument("--incognito")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = None
    for attempt in range(3):
        try:
            driver = webdriver.Chrome(options=chrome_options)
            driver.set_page_load_timeout(45)
            driver.get(ReadConfig.get_url())
            break
        except Exception:
            if driver:
                driver.quit()
                driver = None
            if attempt == 2:
                raise
            time.sleep(10)

    print("Test Starts")

    yield driver
    print("Test Ends")
    driver.quit()
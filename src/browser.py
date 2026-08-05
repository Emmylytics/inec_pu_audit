"""
====================================================
Browser Manager
====================================================
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config import (
    BASE_URL,
    HEADLESS,
    PAGE_LOAD_TIMEOUT,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
)


class Browser:
    """Handles browser setup and teardown."""

    def __init__(self):
        self.driver = None

    def launch(self):
        """Launch Chrome and open the INEC polling unit page."""

        options = webdriver.ChromeOptions()

        if HEADLESS:
            options.add_argument("--headless=new")

        options.add_argument(
            f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}"
        )

        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(
                ChromeDriverManager().install()
            ),
            options=options,
        )

        self.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

        self.driver.get(BASE_URL)

        return self.driver

    def close(self):
        """Close the browser."""

        if self.driver:
            self.driver.quit()
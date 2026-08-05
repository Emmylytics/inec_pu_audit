"""
====================================================
Auditor Module
====================================================
Handles searching and reading polling unit results.
"""

import re
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import (
    SEARCH_BUTTON,
    RESULT_COUNT,
    ELEMENT_WAIT,
)


class Auditor:
    """Handles polling unit auditing."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, ELEMENT_WAIT)

    def click_search(self):
        """
        Click the Search button.
        """

        # Wait until the button is clickable
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, SEARCH_BUTTON)
            )
        )

        # Bring button into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            button
        )

        # Give the page time to settle
        time.sleep(1)

        # Re-fetch the button (avoids stale/intercepted clicks)
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, SEARCH_BUTTON)
            )
        )

        # Click using JavaScript (more reliable on INEC site)
        self.driver.execute_script(
            "arguments[0].click();",
            button
        )

    def get_polling_unit_count(self):
        """
        Read the number of polling units returned
        by the INEC website.
        """

        count_element = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, RESULT_COUNT)
            )
        )

        text = count_element.text.strip()

        print(f"\nSearch Result: {text}")

        match = re.search(r"\d+", text)

        if match:
            return int(match.group())

        return None
"""
====================================================
Navigation Module
====================================================
Handles navigation through the INEC polling unit page.
"""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import (
    STATE_DROPDOWN,
    LGA_DROPDOWN,
    WARD_DROPDOWN,
    ELEMENT_WAIT,
)


class Navigator:
    """Handles navigation through the INEC portal."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, ELEMENT_WAIT)

    # ==================================================
    # GETTERS
    # ==================================================

    def get_states(self):
        """Return all available states."""

        dropdown = self.wait.until(
            EC.presence_of_element_located(
                (By.ID, STATE_DROPDOWN)
            )
        )

        return [
            option.text.strip()
            for option in Select(dropdown).options
            if option.text.strip() != "Choose State"
        ]

    def get_lgas(self):
        """Return all LGAs."""

        self.wait.until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, LGA_DROPDOWN)
                ).options
            ) > 1
        )

        time.sleep(2)

        dropdown = self.driver.find_element(
            By.ID,
            LGA_DROPDOWN
        )

        return [
            option.text.strip()
            for option in Select(dropdown).options
            if option.text.strip() != "Choose LGA"
        ]

    def get_wards(self):
        """Return all wards."""

        self.wait.until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, WARD_DROPDOWN)
                ).options
            ) > 1
        )

        time.sleep(2)

        dropdown = self.driver.find_element(
            By.ID,
            WARD_DROPDOWN
        )

        wards = []

        print("\nWard options currently in the dropdown:\n")

        for option in Select(dropdown).options:

            ward = option.text.strip()

            print(f"'{ward}'")

            if ward != "Choose Ward":
                wards.append(ward)

        return wards

    # ==================================================
    # ACTIONS
    # ==================================================

    def select_state(self, state_name):
        """Select state."""

        dropdown = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, STATE_DROPDOWN)
            )
        )

        Select(dropdown).select_by_visible_text(state_name)

        time.sleep(1)

        self.wait.until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, LGA_DROPDOWN)
                ).options
            ) > 1
        )

        time.sleep(2)

    def select_lga(self, lga_name):
        """Select LGA."""

        dropdown = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, LGA_DROPDOWN)
            )
        )

        Select(dropdown).select_by_visible_text(lga_name)

        time.sleep(1)

        self.wait.until(
            lambda d: len(
                Select(
                    d.find_element(By.ID, WARD_DROPDOWN)
                ).options
            ) > 1
        )

        time.sleep(2)

    def select_ward(self, ward_name):
        """Select ward."""

        dropdown = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, WARD_DROPDOWN)
            )
        )

        Select(dropdown).select_by_visible_text(ward_name)

        time.sleep(1)

        current = Select(dropdown).first_selected_option.text.strip()

        print(f"\nSelecting ward: {ward_name}")
        print(f"Current ward value = {current}")
import pytest
from selenium.webdriver.support.expected_conditions import title_contains

from screens.home import HomeScreen
from screens.accessibility import AccessibilityScreen, AccessibilityNodeQueryingScreen, BaseAccessibilityScreen
from tests.conftest import mobile_driver


@pytest.fixture
def accessibility_screen(mobile_driver):
    home_screen = HomeScreen(mobile_driver)
    home_screen.accessibility.click()
    return AccessibilityScreen(mobile_driver)

def test_node_querying_all_checkboxes(accessibility_screen, mobile_driver, check):
    accessibility_screen.node_querying.click()

    querying_page = AccessibilityNodeQueryingScreen(mobile_driver)
    checkboxes = querying_page.task_list

    check.is_true(len(querying_page.task_list) > 0), "No checkboxes found"

    for checkbox in checkboxes:
        if checkbox.is_checked():
            checkbox.click()

    for index, checkbox in enumerate(checkboxes):
        check.is_false(checkbox.is_checked(), f"Checkbox {index} is not unchecked")

    for checkbox in checkboxes:
        if not checkbox.is_checked():
            checkbox.click()

    for index, checkbox in enumerate(checkboxes):
        check.is_true(checkbox.is_checked(), f"Checkbox {index} is not checked")

def test_node_querying_settings_button(accessibility_screen, mobile_driver, check):
    accessibility_screen.node_querying.click()
    querying_page = AccessibilityNodeQueryingScreen(mobile_driver)

    check.is_true(querying_page.settings.is_displayed(), "Settings button is not displayed")

    querying_page.settings.click()
    expected_package = "com.android.settings"
    check.is_true(mobile_driver.current_package == expected_package, f"Expected package {expected_package} but got {mobile_driver.current_package}")
    check.is_true(querying_page.title.is_displayed(), "It's not the Accessibility page")
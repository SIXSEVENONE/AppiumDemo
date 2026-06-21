from screens.home import HomeScreen
from screens.accessibility import AccessibilityScreen

def test_open_accessibility(mobile_driver, check):
    home_screen = HomeScreen(mobile_driver)
    home_screen.accessibility.click()

    accessibility_screen = AccessibilityScreen(mobile_driver)

    check.is_true(accessibility_screen.node_provider.is_displayed(), "Node provider is not displayed")
    check.is_true(accessibility_screen.node_querying.is_displayed(), "Node querying is not displayed")
    check.is_true(accessibility_screen.service.is_displayed(), "Service is not displayed")
    check.is_true(accessibility_screen.custom_view.is_displayed(), "Custom view is not displayed")
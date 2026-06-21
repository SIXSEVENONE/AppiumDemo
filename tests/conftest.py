import pytest
import os
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture(scope="function")
def mobile_driver():
    apk_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "apps", "ApiDemos-debug.apk"))

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Android Emulator"
    options.app = apk_path
    options.no_reset = False

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()
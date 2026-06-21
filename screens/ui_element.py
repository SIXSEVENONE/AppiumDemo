from appium.webdriver import locator_converter
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UiElement:
    def __init__(self, driver, locator):
        self.driver = driver
        self.locator = locator

    def click (self, timeout=10):
        (WebDriverWait(self.driver, timeout)
         .until(EC.element_to_be_clickable(self.locator))
         .click()
        )

    def is_displayed(self, timeout=10) -> bool:
        try:
            return (WebDriverWait(self.driver, timeout)
                .until(EC.visibility_of_element_located(self.locator))
                .is_displayed())
        except:
            return False

    def is_checked(self) -> bool:
        element = (WebDriverWait(self.driver, 10)
                   .until(EC.element_to_be_clickable(self.locator)))
        return element.get_attribute("checked") == "true"
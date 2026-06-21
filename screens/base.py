from screens.ui_element import UiElement

class BaseScreen:
    def __init__(self, driver):
        self.driver = driver

    def element(self, locator) -> UiElement:
        return UiElement(self.driver, locator)

    def elements(self, locator) -> list[UiElement]:
        web_elements = self.driver.find_elements(*locator)
        return [UiElement(self.driver, (locator[0], f"({locator[1]})[{i+1}]")) for i in range(len(web_elements))]
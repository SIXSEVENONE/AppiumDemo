from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class ContentScreen(BaseScreen):
    _assets_button = (AppiumBy.XPATH, "//*[@text='Assets']")
    _clipboard_button = (AppiumBy.XPATH, "//*[@text='Clipboard']")
    _packages_button = (AppiumBy.XPATH, "//*[@text='Packages']")
    _provider_button = (AppiumBy.XPATH, "//*[@text='Provider']")
    _resources_button = (AppiumBy.XPATH, "//*[@text='Resources']")
    _storage_button = (AppiumBy.XPATH, "//*[@text='Storage']")

    @property
    def assets(self):
        return self.element(self._assets_button)

    @property
    def clipboard(self):
        return self.element(self._clipboard_button)

    @property
    def packages(self):
        return self.element(self._packages_button)

    @property
    def provider(self):
        return self.element(self._provider_button)

    @property
    def resources(self):
        return self.element(self._resources_button)

    @property
    def storage(self):
        return self.element(self._storage_button)
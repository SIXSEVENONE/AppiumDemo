from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

ANDROID_ACCESSIBILITY_TITLE = (AppiumBy.XPATH, "//*[@content-desc='Accessibility']")

class BaseAccessibilityScreen(BaseScreen):
    @property
    def title(self):
        return self.element(ANDROID_ACCESSIBILITY_TITLE)

class AccessibilityScreen(BaseAccessibilityScreen):
    _node_provider_button = (AppiumBy.XPATH, "//*[@text='Accessibility Node Provider']")
    _node_querying_button = (AppiumBy.XPATH, "//*[@text='Accessibility Node Querying']")
    _service_button = (AppiumBy.XPATH, "//*[@text='Accessibility Service']")
    _custom_view_button = (AppiumBy.XPATH, "//*[@text='Custom View']")

    @property
    def node_provider(self):
        return self.element(self._node_provider_button)

    @property
    def node_querying(self):
        return self.element(self._node_querying_button)

    @property
    def service(self):
        return self.element(self._service_button)

    @property
    def custom_view(self):
        return self.element(self._custom_view_button)

class AccessibilityNodeProviderScreen(BaseAccessibilityScreen):
    pass
class AccessibilityNodeQueryingScreen(BaseAccessibilityScreen):
    _all_checkboxes = (AppiumBy.XPATH, "//android.widget.CheckBox")
    _settings_button = (AppiumBy.ID, "io.appium.android.apis:id/button")

    @property
    def settings(self):
        return self.element(self._settings_button)

    @property
    def task_list(self) -> list:
        return self.elements(self._all_checkboxes)

class AccessibilityServiceScreen(BaseAccessibilityScreen):
    pass
class CustomViewScreen(BaseAccessibilityScreen):
    pass
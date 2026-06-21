from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class HomeScreen(BaseScreen):
    _accessibility_button = (AppiumBy.XPATH, "//*[@text='Accessibility']")
    _animation_button = (AppiumBy.XPATH, "//*[@text='Animation']")
    _app_button = (AppiumBy.XPATH, "//*[@text='App']")
    _content_button = (AppiumBy.XPATH, "//*[@text='Content']")
    _graphics_button = (AppiumBy.XPATH, "//*[@text='Graphics']")
    _media_button = (AppiumBy.XPATH, "//*[@text='Media']")
    _nfc_button = (AppiumBy.XPATH, "//*[@text='NFC']")
    _os_button = (AppiumBy.XPATH, "//*[@text='OS']")
    _preference_button = (AppiumBy.XPATH, "//*[@text='Preference']")
    _text_button = (AppiumBy.XPATH, "//*[@text='Text']")
    _view_button = (AppiumBy.XPATH, "//*[@text='View']")

    @property
    def accessibility(self):
        return self.element(self._accessibility_button)

    @property
    def animation(self):
        return self.element(self._animation_button)

    @property
    def app(self):
        return self.element(self._app_button)

    @property
    def content(self):
        return self.element(self._content_button)

    @property
    def graphics(self):
        return self.element(self._graphics_button)

    @property
    def media(self):
        return self.element(self._media_button)

    @property
    def nfc(self):
        return self.element(self._nfc_button)

    @property
    def os(self):
        return self.element(self._os_button)

    @property
    def preference(self):
        return self.element(self._preference_button)

    @property
    def text(self):
        return self.element(self._text_button)

    @property
    def views(self):
        return self.element(self._view_button)
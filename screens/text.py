from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class TextScreen(BaseScreen):
    _key_event_text_button = (AppiumBy.XPATH, "//*[@text='KeyEventText']")
    _linkify_button = (AppiumBy.XPATH, "//*[@text='Linkify']")
    _log_text_box_button = (AppiumBy.XPATH, "//*[@text='LogTextBox']")
    _marquee_button = (AppiumBy.XPATH, "//*[@text='Marquee']")
    _unicode_button = (AppiumBy.XPATH, "//*[@text='Unicode']")

    @property
    def key_event_text(self):
        return self.element(self._key_event_text_button)

    @property
    def linkify(self):
        return self.element(self._linkify_button)

    @property
    def log_text_box(self):
        return self.element(self._log_text_box_button)

    @property
    def marquee(self):
        return self.element(self._marquee_button)

    @property
    def unicode(self):
        return self.element(self._unicode_button)
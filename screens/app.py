from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class AppScreen(BaseScreen):
    _action_bar_button = (AppiumBy.XPATH, "//*[@text='Action Bar']")
    _activity_button = (AppiumBy.XPATH, "//*[@text='Activity']")
    _alarm_button = (AppiumBy.XPATH, "//*[@text='Alarm']")
    _alert_dialogs_button = (AppiumBy.XPATH, "//*[@text='Alert Dialogs']")
    _device_admin_button = (AppiumBy.XPATH, "//*[@text='Device Admin']")
    _fragment_button = (AppiumBy.XPATH, "//*[@text='Fragment']")
    _launcher_shortcuts_button = (AppiumBy.XPATH, "//*[@text='Launcher Shortcuts']")
    _loader_button = (AppiumBy.XPATH, "//*[@text='Loader']")
    _menu_button = (AppiumBy.XPATH, "//*[@text='Menu']")
    _notification_button = (AppiumBy.XPATH, "//*[@text='Notification']")
    _search_button = (AppiumBy.XPATH, "//*[@text='Search']")
    _service_button = (AppiumBy.XPATH, "//*[@text='Service']")
    _text_to_speech_button = (AppiumBy.XPATH, "//*[@text='Text-To-Speech']")
    _voice_recognition_button = (AppiumBy.XPATH, "//*[@text='Voice Recognition']")

    @property
    def action_bar(self):
        return self.element(self._action_bar_button)

    @property
    def activity(self):
        return self.element(self._activity_button)

    @property
    def alarm(self):
        return self.element(self._alarm_button)

    @property
    def alert_dialogs(self):
        return self.element(self._alert_dialogs_button)

    @property
    def device_admin(self):
        return self.element(self._device_admin_button)

    @property
    def fragment(self):
        return self.element(self._fragment_button)

    @property
    def launcher_shortcuts(self):
        return self.element(self._launcher_shortcuts_button)

    @property
    def loader(self):
        return self.element(self._loader_button)

    @property
    def menu(self):
        return self.element(self._menu_button)

    @property
    def notification(self):
        return self.element(self._notification_button)

    @property
    def search(self):
        return self.element(self._search_button)

    @property
    def service(self):
        return self.element(self._service_button)

    @property
    def text_to_speech(self):
        return self.element(self._text_to_speech_button)

    @property
    def voice_recognition(self):
        return self.element(self._voice_recognition_button)
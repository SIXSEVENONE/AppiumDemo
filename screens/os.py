from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class OsScreen(BaseScreen):
    _morse_code_button = (AppiumBy.XPATH, "//*[@text='Morse Code']")
    _rotation_vector_button = (AppiumBy.XPATH, "//*[@text='Rotation Vector']")
    _sensors_button = (AppiumBy.XPATH, "//*[@text='Sensors']")
    _sms_messaging_button = (AppiumBy.XPATH, "//*[@text='SMS Messaging']")

    @property
    def morse_code(self):
        return self.element(self._morse_code_button)

    @property
    def rotation_vector(self):
        return self.element(self._rotation_vector_button)

    @property
    def sensors(self):
        return self.element(self._sensors_button)

    @property
    def sms_messaging(self):
        return self.element(self._sms_messaging_button)
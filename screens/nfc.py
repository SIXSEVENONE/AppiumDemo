from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class NfcScreen(BaseScreen):
    _foreground_dispatch_button = (AppiumBy.XPATH, "//*[@text='ForegroundDispatch']")
    _foreground_ndef_push_button = (AppiumBy.XPATH, "//*[@text='ForegroundNdefPush']")
    _tech_filter_button = (AppiumBy.XPATH, "//*[@text='TechFilter']")

    @property
    def foreground_dispatch(self):
        return self.element(self._foreground_dispatch_button)

    @property
    def foreground_ndef_push(self):
        return self.element(self._foreground_ndef_push_button)

    @property
    def tech_filter(self):
        return self.element(self._tech_filter_button)
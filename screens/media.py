from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class MediaScreen(BaseScreen):
    _audio_fx_button = (AppiumBy.XPATH, "//*[@text='AudioFx']")
    _media_player_button = (AppiumBy.XPATH, "//*[@text='MediaPlayer']")
    _video_view_button = (AppiumBy.XPATH, "//*[@text='VideoView']")
    
    @property
    def audio_fx(self):
        return self.element(self._audio_fx_button)

    @property
    def media_player(self):
        return self.element(self._media_player_button)

    @property
    def video_view(self):
        return self.element(self._video_view_button)
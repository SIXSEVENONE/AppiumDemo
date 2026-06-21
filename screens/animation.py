from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class AnimationScreen(BaseScreen):
    _bouncing_balls_button = (AppiumBy.XPATH, "//*[@text='Bouncing Balls']")
    _cloning_button = (AppiumBy.XPATH, "//*[@text='Cloning']")
    _custom_evaluator_button = (AppiumBy.XPATH, "//*[@text='Custom Evaluator']")
    _default_layout_animations_button = (AppiumBy.XPATH, "//*[@text='Default Layout Animations']")
    _events_button = (AppiumBy.XPATH, "//*[@text='Events']")
    _hide_show_animations_button = (AppiumBy.XPATH, "//*[@text='Hide-Show Animations']")
    _layout_animations_button = (AppiumBy.XPATH, "//*[@text='Layout Animations']")
    _loading_button = (AppiumBy.XPATH, "//*[@text='Loading']")
    _multiple_properties_button = (AppiumBy.XPATH, "//*[@text='Multiple Properties']")
    _reversing_button = (AppiumBy.XPATH, "//*[@text='Reversing']")
    _seeking_button = (AppiumBy.XPATH, "//*[@text='Seeking']")
    _view_flip_button = (AppiumBy.XPATH, "//*[@text='View Flip']")

    @property
    def bouncing_balls(self):
        return self.element(self._bouncing_balls_button)

    @property
    def cloning(self):
        return self.element(self._cloning_button)

    @property
    def custom_evaluator(self):
        return self.element(self._custom_evaluator_button)

    @property
    def default_layout_animations(self):
        return self.element(self._default_layout_animations_button)

    @property
    def events(self):
        return self.element(self._events_button)

    @property
    def hide_show_animations(self):
        return self.element(self._hide_show_animations_button)

    @property
    def layout_animations(self):
        return self.element(self._layout_animations_button)

    @property
    def loading(self):
        return self.element(self._loading_button)

    @property
    def multiple_properties(self):
        return self.element(self._multiple_properties_button)

    @property
    def reversing(self):
        return self.element(self._reversing_button)

    @property
    def seeking(self):
        return self.element(self._seeking_button)

    @property
    def view_flip(self):
        return self.element(self._view_flip_button)
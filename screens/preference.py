from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class PreferenceScreen(BaseScreen):
    _preferences_from_xml_button = (AppiumBy.XPATH, "//*[@text='1. Preferences from XML']")
    _launching_preferences_button = (AppiumBy.XPATH, "//*[@text='2. Launching preferences']")
    _preference_dependencies_button = (AppiumBy.XPATH, "//*[@text='3. Preference dependencies']")
    _default_values_button = (AppiumBy.XPATH, "//*[@text='4. Default values']")
    _preferences_from_code_button = (AppiumBy.XPATH, "//*[@text='5. Preferences from code']")
    _advanced_preferences_button = (AppiumBy.XPATH, "//*[@text='6. Advanced preferences']")
    _fragment_button = (AppiumBy.XPATH, "//*[@text='7. Fragment']")
    _headers_button = (AppiumBy.XPATH, "//*[@text='8. Headers']")
    _switch_button = (AppiumBy.XPATH, "//*[@text='9. Switch']")

    @property
    def preferences_from_xml(self):
        return self.element(self._preferences_from_xml_button)

    @property
    def launching_preferences(self):
        return self.element(self._launching_preferences_button)

    @property
    def preference_dependencies(self):
        return self.element(self._preference_dependencies_button)

    @property
    def default_values(self):
        return self.element(self._default_values_button)

    @property
    def preferences_from_code(self):
        return self.element(self._preferences_from_code_button)

    @property
    def advanced_preferences(self):
        return self.element(self._advanced_preferences_button)

    @property
    def fragment(self):
        return self.element(self._fragment_button)

    @property
    def headers(self):
        return self.element(self._headers_button)

    @property
    def switch(self):
        return self.element(self._switch_button)
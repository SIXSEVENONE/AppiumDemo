from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class ViewsScreen(BaseScreen):
    _animation_button = (AppiumBy.XPATH, "//*[@text='Animation']")
    _auto_complete_button = (AppiumBy.XPATH, "//*[@text='Auto Complete']")
    _buttons_button = (AppiumBy.XPATH, "//*[@text='Buttons']")
    _chronometer_button = (AppiumBy.XPATH, "//*[@text='Chronometer']")
    _controls_button = (AppiumBy.XPATH, "//*[@text='Controls']")
    _custom_button = (AppiumBy.XPATH, "//*[@text='Custom']")
    _date_widgets_button = (AppiumBy.XPATH, "//*[@text='Date Widgets']")
    _drag_and_drop_button = (AppiumBy.XPATH, "//*[@text='Drag and Drop']")
    _expandable_lists_button = (AppiumBy.XPATH, "//*[@text='Expandable Lists']")
    _focus_button = (AppiumBy.XPATH, "//*[@text='Focus']")
    _gallery_button = (AppiumBy.XPATH, "//*[@text='Gallery']")
    _game_controller_input_button = (AppiumBy.XPATH, "//*[@text='Game Controller Input']")
    _grid_button = (AppiumBy.XPATH, "//*[@text='Grid']")
    _hover_events_button = (AppiumBy.XPATH, "//*[@text='Hover Events']")
    _image_button = (AppiumBy.XPATH, "//*[@text='ImageButton']")
    _image_switcher_button = (AppiumBy.XPATH, "//*[@text='ImageSwitcher']")
    _image_view_button = (AppiumBy.XPATH, "//*[@text='ImageView']")
    _layout_animation_button = (AppiumBy.XPATH, "//*[@text='Layout Animation']")
    _layouts_button = (AppiumBy.XPATH, "//*[@text='Layouts']")
    _lists_button = (AppiumBy.XPATH, "//*[@text='Lists']")
    _picker_button = (AppiumBy.XPATH, "//*[@text='Picker']")
    _popup_menu_button = (AppiumBy.XPATH, "//*[@text='Popup Menu']")
    _progress_bar_button = (AppiumBy.XPATH, "//*[@text='Progress Bar']")
    _radio_group_button = (AppiumBy.XPATH, "//*[@text='Radio Group']")
    _rating_bar_button = (AppiumBy.XPATH, "//*[@text='Rating Bar']")
    _rotating_button = (AppiumBy.XPATH, "//*[@text='Rotating Button']")
    _scroll_bars_button = (AppiumBy.XPATH, "//*[@text='ScrollBars']")
    _search_view_button = (AppiumBy.XPATH, "//*[@text='Search View']")
    _secure_view_button = (AppiumBy.XPATH, "//*[@text='Secure View']")
    _seek_bar_button = (AppiumBy.XPATH, "//*[@text='Seek Bar']")
    _spinner_button = (AppiumBy.XPATH, "//*[@text='Spinner']")
    _splitting_touches_button = (AppiumBy.XPATH, "//*[contains(@text, 'Splitting Touches')]")
    _switches_button = (AppiumBy.XPATH, "//*[@text='Switches']")
    _system_ui_visibility_button = (AppiumBy.XPATH, "//*[@text='System UI Visibility']")
    _tabs_button = (AppiumBy.XPATH, "//*[@text='Tabs']")
    _text_clock_button = (AppiumBy.XPATH, "//*[@text='TextClock']")
    _text_fields_button = (AppiumBy.XPATH, "//*[@text='TextFields']")
    _text_switcher_button = (AppiumBy.XPATH, "//*[@text='TextSwitcher']")
    _visibility_button = (AppiumBy.XPATH, "//*[@text='Visibility']")
    _web_view_button = (AppiumBy.XPATH, "//*[@text='WebView']")
    _web_view2_button = (AppiumBy.XPATH, "//*[@text='WebView2']")
    _web_view3_button = (AppiumBy.XPATH, "//*[@text='WebView3']")

    @property
    def animation(self):
        return self.element(self._animation_button)

    @property
    def auto_complete(self):
        return self.element(self._auto_complete_button)

    @property
    def buttons(self):
        return self.element(self._buttons_button)

    @property
    def chronometer(self):
        return self.element(self._chronometer_button)

    @property
    def controls(self):
        return self.element(self._controls_button)

    @property
    def custom(self):
        return self.element(self._custom_button)

    @property
    def date_widgets(self):
        return self.element(self._date_widgets_button)

    @property
    def drag_and_drop(self):
        return self.element(self._drag_and_drop_button)

    @property
    def expandable_lists(self):
        return self.element(self._expandable_lists_button)

    @property
    def focus(self):
        return self.element(self._focus_button)

    @property
    def gallery(self):
        return self.element(self._gallery_button)

    @property
    def game_controller_input(self):
        return self.element(self._game_controller_input_button)

    @property
    def grid(self):
        return self.element(self._grid_button)

    @property
    def hover_events(self):
        return self.element(self._hover_events_button)

    @property
    def image_button(self):
        return self.element(self._image_button)

    @property
    def image_switcher(self):
        return self.element(self._image_switcher_button)

    @property
    def image_view(self):
        return self.element(self._image_view_button)

    @property
    def layout_animation(self):
        return self.element(self._layout_animation_button)

    @property
    def layouts(self):
        return self.element(self._layouts_button)

    @property
    def lists(self):
        return self.element(self._lists_button)

    @property
    def picker(self):
        return self.element(self._picker_button)

    @property
    def popup_menu(self):
        return self.element(self._popup_menu_button)

    @property
    def progress_bar(self):
        return self.element(self._progress_bar_button)

    @property
    def radio_group(self):
        return self.element(self._radio_group_button)

    @property
    def rating_bar(self):
        return self.element(self._rating_bar_button)

    @property
    def rotating_button(self):
        return self.element(self._rotating_button)

    @property
    def scroll_bars(self):
        return self.element(self._scroll_bars_button)

    @property
    def search_view(self):
        return self.element(self._search_view_button)

    @property
    def secure_view(self):
        return self.element(self._secure_view_button)

    @property
    def seek_bar(self):
        return self.element(self._seek_bar_button)

    @property
    def spinner(self):
        return self.element(self._spinner_button)

    @property
    def splitting_touches(self):
        return self.element(self._splitting_touches_button)

    @property
    def switches(self):
        return self.element(self._switches_button)

    @property
    def system_ui_visibility(self):
        return self.element(self._system_ui_visibility_button)

    @property
    def tabs(self):
        return self.element(self._tabs_button)

    @property
    def text_clock(self):
        return self.element(self._text_clock_button)

    @property
    def text_fields(self):
        return self.element(self._text_fields_button)

    @property
    def text_switcher(self):
        return self.element(self._text_switcher_button)

    @property
    def visibility(self):
        return self.element(self._visibility_button)

    @property
    def web_view(self):
        return self.element(self._web_view_button)

    @property
    def web_view2(self):
        return self.element(self._web_view2_button)

    @property
    def web_view3(self):
        return self.element(self._web_view3_button)
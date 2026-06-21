from appium.webdriver.common.appiumby import AppiumBy
from screens.base import BaseScreen

class GraphicsScreen(BaseScreen):
    _alpha_bitmap_button = (AppiumBy.XPATH, "//*[@text='AlphaBitmap']")
    _animate_drawables_button = (AppiumBy.XPATH, "//*[@text='AnimateDrawables']")
    _arcs_button = (AppiumBy.XPATH, "//*[@text='Arcs']")
    _bitmap_decode_button = (AppiumBy.XPATH, "//*[@text='BitmapDecode']")
    _bitmap_mesh_button = (AppiumBy.XPATH, "//*[@text='BitmapMesh']")
    _bitmap_pixels_button = (AppiumBy.XPATH, "//*[@text='BitmapPixels']")
    _camera_preview_button = (AppiumBy.XPATH, "//*[@text='CameraPreview']")
    _clipping_button = (AppiumBy.XPATH, "//*[@text='Clipping']")
    _color_filters_button = (AppiumBy.XPATH, "//*[@text='ColorFilters']")
    _color_matrix_button = (AppiumBy.XPATH, "//*[@text='ColorMatrix']")
    _compass_button = (AppiumBy.XPATH, "//*[@text='Compass']")
    _create_bitmap_button = (AppiumBy.XPATH, "//*[@text='CreateBitmap']")
    _density_button = (AppiumBy.XPATH, "//*[@text='Density']")
    _drawable_button = (AppiumBy.XPATH, "//*[@text='Drawable']")
    _finger_paint_button = (AppiumBy.XPATH, "//*[@text='FingerPaint']")
    _layers_button = (AppiumBy.XPATH, "//*[@text='Layers']")
    _measure_text_button = (AppiumBy.XPATH, "//*[@text='MeasureText']")
    _opengl_es_button = (AppiumBy.XPATH, "//*[@text='OpenGL ES']")
    _path_effects_button = (AppiumBy.XPATH, "//*[@text='PathEffects']")
    _path_fill_types_button = (AppiumBy.XPATH, "//*[@text='PathFillTypes']")
    _patterns_button = (AppiumBy.XPATH, "//*[@text='Patterns']")
    _pictures_button = (AppiumBy.XPATH, "//*[@text='Pictures']")
    _points_button = (AppiumBy.XPATH, "//*[@text='Points']")
    _poly_to_poly_button = (AppiumBy.XPATH, "//*[@text='PolyToPoly']")
    _purgeable_bitmap_button = (AppiumBy.XPATH, "//*[@text='PurgeableBitmap']")
    _regions_button = (AppiumBy.XPATH, "//*[@text='Regions']")
    _round_rects_button = (AppiumBy.XPATH, "//*[@text='RoundRects']")
    _scale_to_fit_button = (AppiumBy.XPATH, "//*[@text='ScaleToFit']")
    _sensor_test_button = (AppiumBy.XPATH, "//*[@text='SensorTest']")
    _surface_window_button = (AppiumBy.XPATH, "//*[@text='Surface Window']")
    _surface_view_overlay_button = (AppiumBy.XPATH, "//*[@text='SurfaceView Overlay']")
    _sweep_button = (AppiumBy.XPATH, "//*[@text='Sweep']")
    _text_align_button = (AppiumBy.XPATH, "//*[@text='Text Align']")
    _touch_paint_button = (AppiumBy.XPATH, "//*[@text='Touch Paint']")
    _typefaces_button = (AppiumBy.XPATH, "//*[@text='Typefaces']")
    _unicode_chart_button = (AppiumBy.XPATH, "//*[@text='UnicodeChart']")
    _vertices_button = (AppiumBy.XPATH, "//*[@text='Vertices']")
    _xfermodes_button = (AppiumBy.XPATH, "//*[@text='Xfermodes']")

    @property
    def alpha_bitmap(self):
        return self.element(self._alpha_bitmap_button)

    @property
    def animate_drawables(self):
        return self.element(self._animate_drawables_button)

    @property
    def arcs(self):
        return self.element(self._arcs_button)

    @property
    def bitmap_decode(self):
        return self.element(self._bitmap_decode_button)

    @property
    def bitmap_mesh(self):
        return self.element(self._bitmap_mesh_button)

    @property
    def bitmap_pixels(self):
        return self.element(self._bitmap_pixels_button)

    @property
    def camera_preview(self):
        return self.element(self._camera_preview_button)

    @property
    def clipping(self):
        return self.element(self._clipping_button)

    @property
    def color_filters(self):
        return self.element(self._color_filters_button)

    @property
    def color_matrix(self):
        return self.element(self._color_matrix_button)

    @property
    def compass(self):
        return self.element(self._compass_button)

    @property
    def create_bitmap(self):
        return self.element(self._create_bitmap_button)

    @property
    def density(self):
        return self.element(self._density_button)

    @property
    def drawable(self):
        return self.element(self._drawable_button)

    @property
    def finger_paint(self):
        return self.element(self._finger_paint_button)

    @property
    def layers(self):
        return self.element(self._layers_button)

    @property
    def measure_text(self):
        return self.element(self._measure_text_button)

    @property
    def opengl_es(self):
        return self.element(self._opengl_es_button)

    @property
    def path_effects(self):
        return self.element(self._path_effects_button)

    @property
    def path_fill_types(self):
        return self.element(self._path_fill_types_button)

    @property
    def patterns(self):
        return self.element(self._patterns_button)

    @property
    def pictures(self):
        return self.element(self._pictures_button)

    @property
    def points(self):
        return self.element(self._points_button)

    @property
    def poly_to_poly(self):
        return self.element(self._poly_to_poly_button)

    @property
    def purgeable_bitmap(self):
        return self.element(self._purgeable_bitmap_button)

    @property
    def regions(self):
        return self.element(self._regions_button)

    @property
    def round_rects(self):
        return self.element(self._round_rects_button)

    @property
    def scale_to_fit(self):
        return self.element(self._scale_to_fit_button)

    @property
    def sensor_test(self):
        return self.element(self._sensor_test_button)

    @property
    def surface_window(self):
        return self.element(self._surface_window_button)

    @property
    def surface_view_overlay(self):
        return self.element(self._surface_view_overlay_button)

    @property
    def sweep(self):
        return self.element(self._sweep_button)

    @property
    def text_align(self):
        return self.element(self._text_align_button)

    @property
    def touch_paint(self):
        return self.element(self._touch_paint_button)

    @property
    def typefaces(self):
        return self.element(self._typefaces_button)

    @property
    def unicode_chart(self):
        return self.element(self._unicode_chart_button)

    @property
    def vertices(self):
        return self.element(self._vertices_button)

    @property
    def xfermodes(self):
        return self.element(self._xfermodes_button)
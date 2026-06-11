from ...abstract_classes.ElementInterface import ElementInterface


class Pillar(ElementInterface):

    # Filled with left pillar settings in case pillars are symmetric
    data_left = {}

    def __init__(
        self,
        height,
        flange_thickness,
        web_thickness,
        offset_flange,
        offset_web,
        stiffener_width,
    ):
        ElementInterface.__init__(self)
        self._height = height
        self._flange_thickness = flange_thickness
        self._web_thickness = web_thickness
        self._offset_flange = offset_flange
        self._offset_web = offset_web
        self._stiffener_width = stiffener_width

        self._stiffeners = []
        self.set_up_local_point()

    # ------------------- Getters --------------------------

    @property
    def height(self):
        return self._height

    @property
    def flange_thickness(self):
        return self._flange_thickness

    @property
    def web_thickness(self):
        return self._web_thickness

    @property
    def offset_flange(self):
        return self._offset_flange

    @property
    def offset_web(self):
        return self._offset_web

    @property
    def stiffener_width(self):
        return self._stiffener_width

    # ------------------- End Getters -----------------------

# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import math
from .InchesHelper import feet_inches_to_mm

class PrestressedStrandHelper():
    def __init__(self, str_spacing_x, str_spacing_y):
        self.spacing_x = []
        self.spacing_y = []
        self.set_spacing(str_spacing_x, str_spacing_y)

    def set_spacing(self, str_spacing_x, str_spacing_y):
        self.spacing_x = self.parse_spacing_str(str_spacing_x)
        self.spacing_y = self.parse_spacing_str(str_spacing_y)
        return

    def parse_spacing_str(self, str_spacing):
        str_spacing = feet_inches_to_mm(str_spacing)
        template = []
        items = str_spacing.split(',')
        for item in items:
            if '*' in item:
                start = int(item[0 : item.find("*")])
                end = float(item[item.find("*") + 1:])
                template.append((start, end))
            else:
                template.append((1, float(item)))
            
        #create spacings array
        spacing = []
        for temp in template:
            for i in range(temp[0]):
                spacing.append(temp[1])

        return spacing

    def get_x_y_location(self, row, column):
        if row > len(self.spacing_y) or column > len(self.spacing_x):
            return (None, None)
        x = math.fsum(self.spacing_x[0:column])
        y = math.fsum(self.spacing_y[0:row])
        return (x, y)

    def parse_columns(self, str_columns):
        columns = []
        items = str_columns.split(',')
        for item in items:
            if '-' in item:
                start = int(item[0 : item.find("-")])
                end = int(item[item.find("-") + 1:])
                columns.extend(range(start, end + 1))
            else:
                columns.append(int(item))

        return columns
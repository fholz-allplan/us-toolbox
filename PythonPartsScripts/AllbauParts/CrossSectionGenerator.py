# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import NemAll_Python_Geometry as AllplanGeo
import json


class CrossSectionGenerator():
    def __init__(self):
        self.json_string = ""

    def load_json(self, file_path):
        with open(file_path, "r") as read_file:
            data = json.load(read_file)

        self.cross_section_data = []
        for row in data["rows"]:
            self.cross_section_data.append((row["X"], row["Y_start"], row["IsVariable"], row["Y_end"]))

        return self.cross_section_data

    def save_json(self, file_path, cross_section_data):
        data = {
          "rows": []
        }
        for row in cross_section_data:
            data["rows"].append({"X": row[0], "Y_start": row[1], "IsVariable": row[2], "Y_end": row[3]})
        with open(file_path, "w") as write_file:
            json.dump(data, write_file)

        return 

    def get_start_cross_section(self):
        cross_section = AllplanGeo.Polyline3D()
        for row in self.cross_section_data:
            x = row[0]
            y = row[1]
            cross_section += AllplanGeo.Point3D(x, y, 0.)

        return cross_section

    def get_end_cross_section(self):
        cross_section = AllplanGeo.Polyline3D()
        for row in self.cross_section_data:
            x = row[0]
            y = row[1] if row[2] == 0 else row[3]
            cross_section += AllplanGeo.Point3D(x, y, 0.)

        return cross_section

    def get_intermediate_cross_section(self, curr_path_length, total_path_length):
        cross_section = AllplanGeo.Polyline3D()
        for row in self.cross_section_data:
            x = row[0]
            y = row[1] if row[2] == 0 else row[1] - (row[1] - row[3]) / total_path_length * curr_path_length
            cross_section += AllplanGeo.Point3D(x, y, 0.)

        return cross_section
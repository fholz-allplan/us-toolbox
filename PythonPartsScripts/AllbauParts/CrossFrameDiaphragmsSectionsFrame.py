import csv
import os
import sys

import tkinter as tk
from tkinter import Frame, Button, N, S, E, W, Label, Text, Radiobutton, messagebox, ttk, IntVar

from .CrossFrameDiaphragmsSections import StructuralSteelChannel, StructuralWideFlange, StructuralSteelAngle


class CrossSectionFrame(Frame):
    def __init__(self, master=None, is_rounded = False):
        Frame.__init__(self, master)
        self.is_rounded = is_rounded
        self.master.title("Select cross section")
        self.master.grab_set()
        self.master.minsize(300, 150)
        self.setRootGrid()
        self.loaded_data_dict = {}
        self.keys_values = []

        self.detail_type = IntVar()
        self.detail_type.set(3)

        self.value_type = IntVar()
        self.value_type.set(0)

        # if imperial values multiplier = 25.4
        # if metric = 1
        self.multiplier = 25.4

        # detailing values
        self.ddet = ''
        self.bfdet = ''
        self.twdet = ''

        self.createWidgets()
        # self.master.protocol("WM_DELETE_WINDOW", lambda:self.saveAndQuit(tk.Event()))

    def setRootGrid(self):
        self.master.columnconfigure(0, weight=1)
        self.master.rowconfigure(0, weight=1)
        self.grid(sticky=W, pady=10)

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.rowconfigure(3, weight=1)
        self.rowconfigure(4, weight=1)
        self.rowconfigure(5, weight=1)
        self.rowconfigure(6, weight=1)
        self.rowconfigure(7, weight=1)
        self.rowconfigure(8, weight=1)
        self.rowconfigure(9, weight=1)

    def createWidgets(self):
        self.createValueRadioButtonGroup()

        separator = ttk.Separator(self, orient="horizontal")
        separator.grid(column=0, columnspan=2, row=3, sticky=E+W)

        self.createTypeRadioButtonGroup()

        # self.loadFileButton = Button(self, text="Load file", command=lambda: self.load_file(tk.Event()))
        # self.loadFileButton.grid(column=1, columnspan=1, row=3)

        self.createLabel("ChooseSize", "Choose size from list:", 8, 0)

        self.section_combobox = ttk.Combobox(self,
                                             values=[""])
        self.section_combobox.grid(column=1, row=8, padx=10, sticky=E)
        self.section_combobox.current(0)

        self.saveAndQuitButton = Button(self, text="Save and quit", command=lambda: self.saveAndQuit(tk.Event()))
        self.saveAndQuitButton.bind("<Return>", self.saveAndQuit)
        self.saveAndQuitButton.grid(column=0, columnspan=2, row=9, sticky=E+W, padx=10)

    def createTypeRadioButtonGroup(self):
        self.createRadioButton("typeRadiobutton1", "Angle", 0, 4, 0, self.detail_type)
        self.createRadioButton("typeRadiobutton2", "Channel", 1, 5, 0, self.detail_type)
        self.createRadioButton("typeRadiobutton3", "Wide Channel H Beam", 2, 6, 0, self.detail_type)

    def createValueRadioButtonGroup(self):
        self.createRadioButton("valueRadiobutton1", "Imperial values", 0, 1, 0, self.value_type)
        self.createRadioButton("valueRadiobutton2", "Metric values", 1, 2, 0, self.value_type)

    def createRadioButton(self, buttonname, text, value, row, col, tracked_variable):
        self.__dict__[buttonname] = Radiobutton(self, value=value, text=text, variable=tracked_variable,
                                                command=self.radiobutton_changed_handler)
        self.__dict__[buttonname].grid(column=col, row=row, sticky=W, padx=10)


    def radiobutton_changed_handler(self):
        self.loaded_data_dict = {}
        self.keys_values = []
        value_type = self.value_type.get()
        self.load_file(self.detail_type.get(), value_type)

        # if imperial values then multiply by 24.4 to convert to milimeters
        self.multiplier = 25.4 if value_type == 0 else 1

    def createLabel(self, name, text, row, col):
        self.__dict__[name + "Label"] = Label(self, text=text)
        self.__dict__[name + "Label"].grid(column=col, row=row, sticky=W, padx=10, pady=20)

    def createText(self, name, col, row):
        self.__dict__[name] = Text(self, width=20, height=1, wrap="none")
        self.__dict__[name].grid(column=col, row=row)

    def saveAndQuit(self, event):
        def parse_value(val):
            try:
                return float(val)
            except ValueError:
                return str(val)

        try:
            self.chosen_item_name = self.section_combobox.get()
            loaded_data = self.loaded_data_dict[self.chosen_item_name]

            data = {self.keys_values[i]: parse_value(loaded_data[i]) for i in range(len(self.keys_values))}

            # print("\n>>data: ", data)

            section = None

            detail_type = self.detail_type.get()
            value_type = self.value_type.get()

            if detail_type == 0:
                d, bw, t = self.chosen_item_name.split("x")
                data["d"] = self.convert_to_decimal(d[1:])
                data["bw"] = self.convert_to_decimal(bw)
                data["t"] = self.convert_to_decimal(t)
                data["k"] = self.convert_to_decimal(str(data["k"]))
                section = StructuralSteelAngle(data, self.multiplier)
                self.radius = data["d"] / 4
            elif detail_type == 1:
                data["k"] = self.convert_to_decimal(str(data["k"]))
                section = StructuralSteelChannel(data, self.multiplier)
                self.radius = data["tf"] / 2
                self.ddet = str(self.convert_to_decimal(str(data["ddet"])))
                self.bfdet = str(self.convert_to_decimal(str(data["bfdet"])))
                self.twdet = str(self.convert_to_decimal(str(data["twdet"])))
            elif detail_type == 2:
                data["k1"] = self.convert_to_decimal(str(data["k1"]))
                section = StructuralWideFlange(data, self.multiplier)
                self.radius = data["tw"] / 2
                self.ddet = str(self.convert_to_decimal(str(data["ddet"])))
                self.bfdet = str(self.convert_to_decimal(str(data["bfdet"])))
                self.twdet = str(self.convert_to_decimal(str(data["twdet"])))
                # self.k1 = str(self.convert_to_decimal(str(data["k1"])))

            if section:
                self.saved_poly = section.create_poly(self.is_rounded)

            self.quit()
        except:
            print("\nUnexpected error:", sys.exc_info()[0])
            raise

    # return messagebox.showwarning("Warning", "Wrong input %s!" % (info))

    def convert_to_decimal(self, str_number):
        if len(str_number.split("/")) == 1:
            return float(str_number)
        else:
            if " " in str_number.strip():
                integer_part, decimal_part = list(filter(None, str_number.split(" ")))
                numerator, denominator = decimal_part.split("/")
            else:
                integer_part = 0
                numerator, denominator = str_number.split("/")

            return float(numerator) / float(denominator) + float(integer_part)

    def load_file(self, detail_type, value_type):
        path_to_file = os.path.dirname(os.path.abspath(__file__)) + "\\" + self.define_file(detail_type, value_type)
        print(path_to_file)
        print(detail_type)
        print(value_type)
        values_dict = {}
        keys_values = []

        try:
            with open(path_to_file) as csv_file:
                csv_reader = csv.reader(csv_file, delimiter=",")
                line_count = 0
                for row in csv_reader:
                    if line_count == 0:
                        line_count += 1
                        keys_values = row
                    else:
                        line_count += 1
                        item_size = self.create_item_dict(keys_values, row)
                        values_dict[row[0]] = item_size

                self.loaded_data_dict = values_dict
                del keys_values[0]
                self.keys_values = keys_values
                self.update_combobox(values_dict)
        except:
            print("No such file: ", path_to_file)

    def define_file(self, detail_type, value_type):
        file_names_dict = {
            0: {
                0: "imperial_L_type.csv",
                1: "imperial_C_type.csv",
                2: "imperial_W_type.csv"
            },
            1: {
                0: "metric_L_type.csv",
                1: "metric_C_type.csv",
                2: "metric_W_type.csv"
            }
        }

        try:
           return file_names_dict[value_type][detail_type]
        except KeyError:
            return ""

    def update_combobox(self, values_dict):
        combobox_values = list(values_dict.keys())
        self.section_combobox["values"] = combobox_values
        self.section_combobox.current(0)

    def create_item_dict(self, keys, values):
        item_dict = []
        for i, value in enumerate(values):
            if i != 0:
                item_dict.append(value)

        return item_dict

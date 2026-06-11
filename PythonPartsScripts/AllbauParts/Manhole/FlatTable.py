import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
from enum import Enum

class eHorAlign(Enum):
    Left = 0
    Middle = 1
    Right = 2


class eVerAlign(Enum):
    Bottom = 0
    Middle = 1
    Top = 2


class FlatTable:

    def __init__(self, rows, cols):
        # ------- Private
        self.__cols = 0
        self.__rows = 0
        self.table = []
        self.header_names = []
        # ------- Public
        self.Cols = cols
        self.Rows = rows
        self.__default_fill()

    @property
    def Cols(self):
        return self.__cols

    @Cols.setter
    def Cols(self, value):
        if int(value) >= 1:
            self.__cols = int(value)

    @property
    def Rows(self):
        return self.__rows

    @Rows.setter
    def Rows(self, value):
        if int(value) >= 1:
            if int(value) >= self.__rows:
                for i in range(int(value) + 1):
                    if i <= self.__rows:
                        continue
                    else:
                        self.table.append(TableRow(i, self.__cols))
            else:
                for i in range(int(value), self.__rows):
                    self.table.pop()
            self.__rows = int(value)

    @property
    def Header(self):
        return self.header_names

    @Header.setter
    def Header(self, *args):
        if isinstance(args[0], list):
            self.header_names = args[0]
        else:
            for i in range(min(self.__cols, len(args))):
                self.header_names.append(args[i])

    # ------- Public Methods
    def __getitem__(self, ind):
        return self.table[ind]

    def __setitem__(self, ind, value):
        if isinstance(value, list):
            self.table[ind].fill(value)
        else:
            raise ValueError(f'Given value is type of {type(value)} -  not list')

    def get_cell_value(self, i, j):
        return self.table[i][j].Value

    def set_cell_value(self, i, j, value):
        self.table[i][j].Value = value

    def print_table(self):
        self.__print_header()
        for i in range(self.Rows):
            row = f'row {i}:\t'
            for j in range(self.Cols):
                assert isinstance(self.table[i][j], TableCell)
                row += self.table[i][j].ValueAsStr + '\t'
            print(row)

    # ------- Private Methods
    def __default_fill(self):
        for i in range(self.Rows):
            row = TableRow(i, self.Cols)
            self.table.append(row)

    def __print_header(self):
        row = f'header:\t'
        if self.Header:
            for item in self.Header:
                row += str(item) + '\t'
        else:
            for i in range(self.Cols):
                row += str(i) + '\t'
        print(row)


class TableRow:
    def __init__(self, row_num, row_len, data=None):
        # ---------- Private
        self.row_data = [None]*row_len
        self.row_num = 0

        # ---------- Public
        self.RowNum = row_num

        if not data:
            self.__default_fill()
        else:
            self.fill(data)

    @property
    def RowNum(self):
        return self.row_num

    @RowNum.setter
    def RowNum(self, value):
        self.row_num = abs(int(value))

    def __len__(self):
        return len(self.row_data)

    def __getitem__(self, ind):
        return self.row_data[ind]

    def __setitem__(self, ind, value):
        self.row_data[ind] = TableCell(self.row_num, ind, value)

    def fill(self, value_list):
        if len(value_list) <= len(self.row_data):
            for j in range(len(self.row_data)):
                if j <= len(value_list) - 1:
                    yield TableCell(self.row_num, j, value_list[j])
                else:
                    yield TableCell(self.row_num, j, None)
        else:
            raise IndexError(f'Given list length is {len(value_list)}. Table column number is {len(self)}')

    # ---------- Private
    def __default_fill(self):
        for j in range(len(self.row_data)):
            self.row_data[j] = TableCell(self.row_num, j, None)


class TableCell:
    anc_dict = {(eHorAlign.Left.value, eVerAlign.Bottom.value): AllplanBasisElements.TextAlignment.eLeftBottom,
                (eHorAlign.Left.value, eVerAlign.Middle.value): AllplanBasisElements.TextAlignment.eLeftMiddle,
                (eHorAlign.Left.value, eVerAlign.Top.value): AllplanBasisElements.TextAlignment.eLeftTop,
                (eHorAlign.Middle.value, eVerAlign.Bottom.value): AllplanBasisElements.TextAlignment.eMiddleBottom,
                (eHorAlign.Middle.value, eVerAlign.Middle.value): AllplanBasisElements.TextAlignment.eMiddleMiddle,
                (eHorAlign.Middle.value, eVerAlign.Top.value): AllplanBasisElements.TextAlignment.eMiddleTop,
                (eHorAlign.Right.value, eVerAlign.Bottom.value): AllplanBasisElements.TextAlignment.eRightBottom,
                (eHorAlign.Right.value, eVerAlign.Middle.value): AllplanBasisElements.TextAlignment.eRightMiddle,
                (eHorAlign.Right.value, eVerAlign.Top.value): AllplanBasisElements.TextAlignment.eRightTop,}

    def __init__(self, row, col, value):
        # ------- Private
        self.col_num = 0
        self.row_num = 0
        self.value = None

        # ------- Public
        self.ColNum = col
        self.RowNum = row
        self.Value = value
        self.padding = Padding(1, 1, 1, 1)
        self.horizontal_align = eHorAlign.Left
        self.vertical_align = eVerAlign.Bottom

    @property
    def ColNum(self):
        return self.col_num

    @ColNum.setter
    def ColNum(self, value):
        if int(value) >= 1:
            self.col_num = int(value)

    @property
    def RowNum(self):
        return self.row_num

    @RowNum.setter
    def RowNum(self, value):
        if int(value) >= 1:
            self.row_num = int(value)

    @property
    def Value(self):
        return self.value

    @Value.setter
    def Value(self, value):
        self.value = value

    @property
    def ValueAsStr(self):
        return str(self.Value)

    def get_padding_vect(self):
        if self.horizontal_align == eHorAlign.Left:
            x = self.padding.left
        elif self.horizontal_align == eHorAlign.Right:
            x = -self.padding.right
        else:
            x = 0

        if self.vertical_align == eVerAlign.Bottom:
            y = self.padding.bottom
        elif self.vertical_align == eVerAlign.Top:
            y = -self.padding.top
        else:
            y = 0

        return AllplanGeo.Vector2D(x, y)

    @property
    def TextAnc(self):
        return self.anc_dict[(self.horizontal_align.value, self.vertical_align.value)]

    def cell_text_point(self, cell_start_pnt, size_x, size_y, scale=1):
        x = cell_start_pnt.X + size_x*scale/2
        if self.horizontal_align == eHorAlign.Left:
            x = cell_start_pnt.X
        elif self.horizontal_align == eHorAlign.Right:
            x = cell_start_pnt.X + size_x*scale
        y = cell_start_pnt.Y + size_y*scale/2
        if self.vertical_align == eVerAlign.Bottom:
            y = cell_start_pnt.Y
        elif self.vertical_align == eVerAlign.Top:
            y = cell_start_pnt.Y + size_y*scale

        text_pnt = AllplanGeo.Point2D(x, y) + self.get_padding_vect()*scale
        return text_pnt


class AllplanTable(FlatTable):
    def __init__(self, cols, rows):
        self.rows_size_list = [8]
        self.cols_size_list = [15]
        self.__vert_align = eVerAlign.Bottom
        self.__hor_align = eHorAlign.Left
        super().__init__(cols, rows)
        self.cols_size_list = [15]*self.Cols
        self.rows_size_list = [8]*self.Rows
        self.header_height = 15
        self.com_prop = AllplanBaseElements.CommonProperties()
        self.header_text_prop = AllplanBasisElements.TextProperties()
        self.text_prop = AllplanBasisElements.TextProperties()
        self.__scale = 1
        self.base_pnt = AllplanGeo.Point2D()
        self.VerticalAlignment = eVerAlign.Bottom
        self.HorizontalAlignment = eHorAlign.Left

    @property
    def Rows(self):
        return FlatTable.Rows.fget(self)

    @Rows.setter
    def Rows(self, value):
        new_val = int(value)
        FlatTable.Rows.fset(self, new_val)
        if new_val < len(self.rows_size_list):
            self.rows_size_list = self.rows_size_list[0: new_val]
        else:
            last_height = self.rows_size_list[-1]
            self.rows_size_list += [last_height]*(new_val - len(self.rows_size_list))

    def draw_table(self):
        it_hor = self.draw_hor_lines()
        it_ver = self.draw_ver_lines()
        it_tex = self.draw_table_text()
        it_h_tex = self.draw_header_text()
        return list(it_hor) + list(it_ver) + list(it_tex) + list(it_h_tex)

    def draw_hor_lines(self):
        cur_y = self.base_pnt.Y
        end_x = self.base_pnt.X + sum(self.cols_size_list)*self.__scale
        # ---------- hor lines coordinates
        y_values = [0, self.header_height] + self.rows_size_list
        for incr_y in y_values:
            cur_y -= incr_y*self.__scale
            line = AllplanGeo.Line2D(self.base_pnt.X, cur_y, end_x, cur_y)
            model_ele = AllplanBasisElements.ModelElement2D(self.com_prop, line)
            yield model_ele

    def draw_ver_lines(self):
        cur_x = self.base_pnt.X
        end_y = self.base_pnt.Y - sum(self.rows_size_list) * self.__scale - self.header_height*self.__scale
        # ---------- hor lines coordinates
        x_values = [0] + self.cols_size_list
        for incr_x in x_values:
            cur_x += incr_x * self.__scale
            line = AllplanGeo.Line2D(cur_x, self.base_pnt.Y, cur_x, end_y)
            model_ele = AllplanBasisElements.ModelElement2D(self.com_prop, line)
            yield model_ele

    def draw_header_text(self, anchor_pnt='center'):
        if self.header_names:
            for j in range(self.Cols):
                text = self.header_names[j]
                self.header_text_prop.Alignment = AllplanBasisElements.TextAlignment.eMiddleMiddle
                size_x = self.cols_size_list[j]
                text_pnt = (self.get_header_cell_start_pnt(j) +
                            AllplanGeo.Vector2D(0.5*size_x, 0.5*self.header_height)*self.Scale)  # <-- Не рациональная реализация
                yield AllplanBasisElements.TextElement(self.com_prop,
                                                       self.header_text_prop,
                                                       text,
                                                       text_pnt)

    def draw_table_text(self):
        for i in range(self.Rows):
            for j in range(self.Cols):
                text = self.table[i][j].ValueAsStr
                self.text_prop.Alignment = self.table[i][j].TextAnc
                size_x, size_y = self.get_cell_size(i, j)
                text_pnt = self.table[i][j].cell_text_point(self.get_cell_start_pnt(i, j), size_x, size_y, self.Scale)
                yield AllplanBasisElements.TextElement(self.com_prop,
                                                       self.text_prop,
                                                       text,
                                                       text_pnt)

    def set_cols_size(self, *args):
        if len(args) == self.Cols:
            self.cols_size_list = list(args)
        else:
            raise IndexError('Given args count and table columns count are not equal')

    def get_header_cell_start_pnt(self, col):
        return self.base_pnt + AllplanGeo.Vector2D(sum(self.cols_size_list[:col]), -self.header_height)*self.Scale

    def get_cell_start_pnt(self, row, col):
        table_data_base_pnt = (self.base_pnt + AllplanGeo.Vector2D(0, -self.header_height)*self.Scale
                               + AllplanGeo.Vector2D(0, -self.rows_size_list[0])*self.Scale)
        cell_pnt = table_data_base_pnt + AllplanGeo.Vector2D(sum(self.cols_size_list[:col]),
                                                             -sum(self.rows_size_list[:row]))*self.Scale

        return cell_pnt

    def get_cell_size(self, row, col):
        return self.cols_size_list[col], self.rows_size_list[row]

    @property
    def Scale(self):
        return self.__scale

    @Scale.setter
    def Scale(self, value):
        self.__scale = abs(value)

    @property
    def VerticalAlignment(self):
        return self.__vert_align

    @VerticalAlignment.setter
    def VerticalAlignment(self, value):
        self.__vert_align = value
        for i in range(self.Rows):
            for j in range(self.Cols):
                self.table[i][j].vertical_align = value

    @property
    def HorizontalAlignment(self):
        return self.__hor_align

    @HorizontalAlignment.setter
    def HorizontalAlignment(self, value):
        self.__hor_align = value
        for i in range(self.Rows):
            for j in range(self.Cols):
                self.table[i][j].horizontal_align = value


class Padding:
    def __init__(self, left=0, right=0, top=0, bottom=0):
        self.left = left
        self.right = right
        self.top = top
        self.bottom = bottom

# ------- SelfTest
if __name__ == '__main__':
    table = AllplanTable(1, 4)
    table.Rows = 3
    table.set_cell_value(2, 2, 86)
    table.set_cell_value(0, 1, 'Chiks')

    table.set_cols_size(10, 15, 60, 20)
    table.print_table()
    print(table.rows_size_list)
    # model_ele = table.draw_table()
    table.Rows = 8

    # print(model_ele)
    table.print_table()
    print(table.rows_size_list)

    table.Rows = 2
    table.print_table()
    print(table.rows_size_list)

    table.Rows = 4
    table.print_table()
    print(table.rows_size_list)
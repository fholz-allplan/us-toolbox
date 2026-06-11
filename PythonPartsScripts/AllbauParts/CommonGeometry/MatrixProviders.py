# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
from AllbauLibrary.StdReinfShapeBuilder.RotationAngles import RotationAngles
import NemAll_Python_Geometry as AllplanGeo

class BoxMatrixProvider:
    mat_types = {'top': (-0.5, -0.5, 1., 0., 0., 0.),
                 'bottom': (-0.5, -0.5, 0., 0., 0., 0.),
                 'front': (-0.5, -0.5, 0., 90., 0., 0.),
                 'back': (0.5, 0.5, 0., 90., 0., 180.),
                 'left': (-0.5, 0.5, 0., 90., 0., 270.),
                 'right': (0.5, -0.5, 0., 90., 0., 90.)}

    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height
        self.moves = []
        self.rotations = []

    def get_matrix(self, side):
        config = self.mat_types[side]
        rot_angles = RotationAngles(config[3], config[4], config[5])
        matrix = rot_angles.get_rotation_matrix()
        matrix.Translate(AllplanGeo.Vector3D(self.length * config[0],
                                             config[1] * self.width,
                                             config[2] * self.height))
        if side == 'bottom':
            matrix.Scaling(1, 1, -1)  # <--Need invert Z axis

        for axis_line, angle in self.rotations:
            matrix.Rotation(axis_line, angle)

        for move_vec in self.moves:
            matrix.Translate(move_vec)

        return matrix

    def GlobalMove(self, move_vector):
        assert isinstance(move_vector, AllplanGeo.Vector3D)
        self.moves.append(move_vector)

    def GlobalRotate(self, axis_line, angle):
        assert isinstance(angle, AllplanGeo.Angle)
        self.rotations.append((axis_line, angle))


def check_matrix3D_compatibility(mat1, mat2, trace=False):
    """
    Method checks given matrices angles
    :param mat1:    NemAll_Python_Geometry.Matrix3D
    :param mat2:    NemAll_Python_Geometry.Matrix3D
    :return:        bool - True if angles are equal
    """
    if trace:
        print(80*'=' + '\ncheck_matrix3D_compatibility Trace')
        print(mat1)
        print()
        print(mat2)
        print(80 * '=')


    for i in range(0, 3):
        if mat1[i] != mat2[i]:
            return False
    for i in range(4, 7):
        if mat1[i] != mat2[i]:
            return False
    for i in range(8, 11):
        if mat1[i] != mat2[i]:
            return False
    return True

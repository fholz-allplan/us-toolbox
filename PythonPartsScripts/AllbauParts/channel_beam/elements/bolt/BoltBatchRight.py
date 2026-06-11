from ...abstract_classes.RightSided import RightSided
from .BoltBatch import BoltBatch


class BoltBatchRight(BoltBatch, RightSided):
    def __init__(
        self,
        diameter,
        bolts_number_x,
        bolts_number_z,
        edge_distance,
        placement_width,
        placement_height,
        is_shown,
        symmetric,
    ):
        if symmetric:
            if not BoltBatch.data_left:
                raise Exception("Dictionary BoltBatch.data_left is empty!")

            BoltBatch.__init__(
                self,
                BoltBatch.data_left["diameter"],
                BoltBatch.data_left["bolts_number_x"],
                BoltBatch.data_left["bolts_number_z"],
                BoltBatch.data_left["edge_distance"],
                BoltBatch.data_left["placement_width"],
                BoltBatch.data_left["placement_height"],
                BoltBatch.data_left["is_shown"],
            )
        else:
            BoltBatch.__init__(
                self,
                diameter,
                bolts_number_x,
                bolts_number_z,
                edge_distance,
                placement_width,
                placement_height,
                is_shown,
            )
        RightSided.__init__(self, symmetric)

    def __str__(self):
        return "Bolt batch right"

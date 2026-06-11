from .BoltBatch import BoltBatch


class BoltBatchLeft(BoltBatch):
    def __init__(
        self,
        diameter,
        bolts_number_x,
        bolts_number_z,
        edge_distance,
        placement_width,
        placement_height,
        is_shown,
    ):
        super().__init__(
            diameter,
            bolts_number_x,
            bolts_number_z,
            edge_distance,
            placement_width,
            placement_height,
            is_shown,
        )
        BoltBatch.data_left["diameter"] = diameter
        BoltBatch.data_left["bolts_number_x"] = bolts_number_x
        BoltBatch.data_left["bolts_number_z"] = bolts_number_z
        BoltBatch.data_left["edge_distance"] = edge_distance
        BoltBatch.data_left["placement_width"] = placement_width
        BoltBatch.data_left["placement_height"] = placement_height
        BoltBatch.data_left["is_shown"] = is_shown

    def __str__(self):
        return "Bolt batch left"

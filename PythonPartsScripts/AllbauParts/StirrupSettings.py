# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
class StirrupSettings():
    def __init__(self, total_width, width, height, placement_start_point, placement_end_point, concrete_cover,
                 concrete_grade, concrete_cover_start, diameter, bending_roller, steel_grade, distance, 
                 stirrup_type, hook_length, count, offset, two_stirrups_connection_type):
        #----------------- general parameter values
        self.total_width                = total_width
        self.width                      = width
        self.height                     = height
        self.placement_start_point      = placement_start_point
        self.placement_end_point        = placement_end_point

        #----------------- reinforcement parameter values
        self.concrete_grade             = concrete_grade
        self.concrete_cover_start       = concrete_cover_start
        self.diameter                   = diameter
        self.bending_roller             = bending_roller
        self.steel_grade                = steel_grade
        self.distance                   = distance
        self.stirrup_type               = stirrup_type
        self.hook_length                = hook_length
        self.count                      = count

        self.concrete_cover             = concrete_cover

        self.offset                     = offset

        self.two_stirrups_connection_type = two_stirrups_connection_type
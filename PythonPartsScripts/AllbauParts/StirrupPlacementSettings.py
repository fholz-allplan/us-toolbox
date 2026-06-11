# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
class StirrupPlacementSettings():
    def __init__(self, total_width, width, height, length, concrete_cover,
                 concrete_grade, bending_roller, steel_grade,
                 stirrup_type, hook_length, offset, two_stirrups_connection_type):
        #----------------- general parameter values
        self.total_width                = total_width
        self.width                      = width
        self.height                     = height
        self.length                     = length

        #----------------- reinforcement parameter values
        self.concrete_grade             = concrete_grade
        self.bending_roller             = bending_roller
        self.steel_grade                = steel_grade
        self.stirrup_type               = stirrup_type
        self.hook_length                = hook_length

        self.concrete_cover             = concrete_cover

        self.offset                     = offset

        self.two_stirrups_connection_type = two_stirrups_connection_type




    def set_area_fields_by_count(self, spacing_area_1, bars_amount_area_1, diameter_area_1, 
                        spacing_area_2, bars_amount_area_2, diameter_area_2, 
                        spacing_area_3, diameter_area_3,
                        same_as_left_end_ledge, 
                        spacing_area_4, bars_amount_area_4, diameter_area_4, 
                        concrete_cover_start, concrete_cover_end, 
                        spacing_area_5, bars_amount_area_5, diameter_area_5):
        #Area 1 Fields
        self.concrete_cover_start       = concrete_cover_start
        self.spacing_area_1             = spacing_area_1
        self.bars_amount_area_1         = bars_amount_area_1
        self.diameter_area_1            = diameter_area_1
        
        #Area 2 Fields
        self.spacing_area_2             = spacing_area_2
        self.bars_amount_area_2         = bars_amount_area_2
        self.diameter_area_2            = diameter_area_2

        #Area 3 Fields
        self.spacing_area_3             = spacing_area_3
        self.diameter_area_3            = diameter_area_3
        
        #Area 4 Fields
        self.same_as_left_end_ledge     = same_as_left_end_ledge
        if self.same_as_left_end_ledge:
            self.spacing_area_4             = spacing_area_2
            self.bars_amount_area_4         = bars_amount_area_2
            self.diameter_area_4            = diameter_area_2
        else:
            self.spacing_area_4             = spacing_area_4
            self.bars_amount_area_4         = bars_amount_area_4
            self.diameter_area_4            = diameter_area_4
        
        #Area 5 Fields
        if self.same_as_left_end_ledge:
            self.concrete_cover_end         = concrete_cover_start
            self.spacing_area_5             = spacing_area_1
            self.bars_amount_area_5         = bars_amount_area_1
            self.diameter_area_5            = diameter_area_1
        else:
            self.concrete_cover_end         = concrete_cover_end
            self.spacing_area_5             = spacing_area_5
            self.bars_amount_area_5         = bars_amount_area_5
            self.diameter_area_5            = diameter_area_5


    def set_area_fields_from_to_by_dist(self, placeArea1, spacing_area_1, length_area_1, diameter_area_1, 
                        placeArea2, spacing_area_2, length_area_2, diameter_area_2, 
                        placeArea3, spacing_area_3, diameter_area_3,
                        same_as_left_end_ledge, 
                        placeArea4, spacing_area_4, length_area_4, diameter_area_4, 
                        concrete_cover_start, concrete_cover_end, additional_concrete_cover_start, additional_concrete_cover_end, 
                        placeArea5, spacing_area_5, length_area_5, diameter_area_5):
        #Area 1 Fields
        self.concrete_cover_start       = concrete_cover_start + additional_concrete_cover_start
        self.placeArea1                 = placeArea1
        self.spacing_area_1             = spacing_area_1
        self.length_area_1              = length_area_1
        self.diameter_area_1            = diameter_area_1
        
        #Area 2 Fields
        self.placeArea2                 = placeArea2
        self.spacing_area_2             = spacing_area_2
        self.length_area_2              = length_area_2
        self.diameter_area_2            = diameter_area_2

        #Area 3 Fields
        self.placeArea3                 = placeArea3
        self.spacing_area_3             = spacing_area_3
        self.diameter_area_3            = diameter_area_3
        
        #Area 4 Fields
        self.same_as_left_end_ledge     = same_as_left_end_ledge
        if self.same_as_left_end_ledge:
            self.placeArea4                 = placeArea2
            self.spacing_area_4             = spacing_area_2
            self.length_area_4              = length_area_2
            self.diameter_area_4            = diameter_area_2
        else:
            self.placeArea4                 = placeArea4
            self.spacing_area_4             = spacing_area_4
            self.length_area_4              = length_area_4
            self.diameter_area_4            = diameter_area_4
        
        #Area 5 Fields
        if self.same_as_left_end_ledge:
            self.concrete_cover_end         = concrete_cover_start + additional_concrete_cover_end
            self.placeArea5                 = placeArea1    
            self.spacing_area_5             = spacing_area_1
            self.length_area_5              = length_area_1
            self.diameter_area_5            = diameter_area_1
        else:
            self.concrete_cover_end         = concrete_cover_end + additional_concrete_cover_end
            self.placeArea5                 = placeArea5
            self.spacing_area_5             = spacing_area_5
            self.length_area_5              = length_area_5
            self.diameter_area_5            = diameter_area_5
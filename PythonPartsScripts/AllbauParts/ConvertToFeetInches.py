# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import math

def ConvertToFeetInches(x, afterPoint=5):
    if(afterPoint > 10 or afterPoint < 0):
        raise Exception('Range exceeded. Instance afterPoint can be in range from 0 to 10')
    INCHES_IN_FEET = 12.0
    x = float(x)
    x /= 25.4
    x_feet_inch = ""
    x_feet = ""
    x_inch = ""
    if(abs(x) >= INCHES_IN_FEET):
        x_feet = int(x/INCHES_IN_FEET)
        x_feet_inch += str(x_feet)
        x_feet_inch += "\'"
        x -= x_feet * INCHES_IN_FEET
        x = (abs(x))
       
    x_inch = _getInches(x, afterPoint)
    if(len(x_inch) > 0):
        x_inch += "\""
        if(x_feet != ""):
            x_feet_inch += " "
        x_feet_inch += x_inch
    elif(len(x_feet_inch) == 0):
        x_feet_inch = "0\""
    return x_feet_inch

def _getInches(x, afterPoint):
    if(afterPoint == 0):
        return   "" if int(round(float(x), 0)) == 0 else str(int(round(float(x), 0)))
    x_inch = "%." + str(afterPoint) + "f"
    x_inch %= x 
    for i in range(afterPoint+2):
        if(x_inch[-1] == "0"):
            x_inch = x_inch[:-1]
        else:
            if x_inch[-1] == ".":
                x_inch = x_inch[:-1]
                if(x_inch == "0"):
                    x_inch = ""
            return x_inch
    return x_inch   

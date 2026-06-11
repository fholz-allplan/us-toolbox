# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
import re
from NemAll_Python_AllplanSettings import ImperialUnitService

FEET_REGEX = '(\s+)?\d+[\.]?\d*\''
# TODO: Fix regex d* not proper
INCHES_REGEX = '(\s+)?\d+[\.]?\d*"?'
# TODO: Fix bug with 012'013"
FEET_INCHES_REGEX = '(\s+)?\d+(\.\d+)?\'?\s?(\d+)?(\.\d+)?"?(\s+)?'
FEET_TO_MM = 308.4
INCHES_TO_MM = FEET_TO_MM / 12
DOUBLE_REGEX = '^\d+[\.]?\d*$'

def feet_inches_to_mm(measure_str):
    operands = re.split(', *', measure_str)
    measure_mm = ''
    for operand in operands:
        # splitting operand by multiplier. There might be or not be a multiplier
        num_len = re.split('\*', operand)
        # if there's no multiplier
        if (len(num_len) == 1):
            err, mm = ImperialUnitService.ConvertToMM(num_len[0])
            if err:
                raise Exception()
            measure_mm += str(mm)
        # if there is multiplier
        elif (len(num_len) == 2):
            measure_mm += num_len[0]
            measure_mm += '*'
            err, mm = ImperialUnitService.ConvertToMM(num_len[1])
            if err:
                raise Exception()
            measure_mm += str(mm)
        # length cannot be either 0 or more TODO: Properly handle Exception with message
        else:
            raise Exception()
        # after every iteration we return ', '
        measure_mm += ', '
    # removing the last redundant ', '
    measure_mm = measure_mm[:-2]
    return measure_mm
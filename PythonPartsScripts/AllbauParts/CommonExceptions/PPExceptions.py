# Initial development – Allbau Software GmbH, http://www.allplan-tools.de
class WrongParameterException (Exception):
    def __init__(self, msg):
        self.msg = "Wrong parameter exception: " + msg

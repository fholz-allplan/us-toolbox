"""
Bridge Railing. Allbau Software GmbH
"""
import NemAll_Python_BaseElements as AllplanBaseElements

def write_attr(doc, attrid, attrval):
    AttributeType = AllplanBaseElements.AttributeService.AttributeType
    attrtype = AllplanBaseElements.AttributeService.GetAttributeType(doc, attrid)
    if attrtype == AttributeType.Integer:
        return AllplanBaseElements.AttributeInteger(attrid, int(attrval)) # Anzahl Stufen
    elif attrtype == AttributeType.Double:
        if attrid == 90 or attrid == 89:
            attrval = attrval / 10
        return AllplanBaseElements.AttributeDouble(attrid, float(attrval)) # Steigung
    elif attrtype == AttributeType.String:
        return AllplanBaseElements.AttributeString(attrid, str(attrval)) # Aufpreis Kellerfußsockel
    elif attrtype == AttributeType.StringVec:
        return AllplanBaseElements.AttributeStringVec(attrid, attrval) # Aufpreis Kellerfußsockel
    elif attrtype == AttributeType.Enum:
        return AllplanBaseElements.AttributeEnum(attrid, attrval) # Aufpreis Kellerfußsockel
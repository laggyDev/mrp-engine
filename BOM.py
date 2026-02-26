import pandas as pd
from enum import Enum

#BOM components? Item, ItemType, BomLine, 
    
class ItemType:
    FINISHED_GOOD = "FG"
    SUBASSEMBLY =  "SUB"
    RAW_MATERIAL = "RM"

class Item:
    def __init__(self, item_code: str, description: str, item_type: ItemType, lead_time: int=0):
        if not isinstance(item_type, ItemType):
            return TypeError("item_type must be an instance of ItemType")
        



    id: int #internal unique reference
    item_code: str #business identifier
    description: str #human readable
    item_type: ItemType #FG / SUB / RM
    lead_time: int #lead time calc purpose





#unemployeed AF
#unemployeed AF

import json 
import os

class Storage:
    def __init__(self, filepath):
        self.filepath = filepath
        if not os.path.exists(self.filepath):
            with open(self.filepath, mode="a", encoding="utf8"):
                pass

    def to_JSON(self, data):
        with open(self.filepath, mode="w", encoding="utf8") as f:
            json.dump(data, f,  indent=4, ensure_ascii=False)
        
    def from_JSON(self):
        with open(self.filepath, mode="r", encoding="utf8") as f:
            if os.stat(self.filepath).st_size == 0:
                return []
            else:
                return json.load(f)


            
            

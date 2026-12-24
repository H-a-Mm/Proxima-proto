# Internal Libs

# External Libs

# Local Modules
from .display import Display

class Proxima:
    def __init__(self):
        print("init")

    def display(self, name):
        return Display(name)
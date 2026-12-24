# Internal Libs

# External Libs

# Local Modules
from bin.pipeline.window.winmgr import Win
from utils.tools import Load

class Renderer:
    def __init__(self, ctx, win):
        self.ctx = ctx
        self.window = win

        self.load = Load()
        self.winmgr = Win(self.ctx)

        self.load.config(self.ctx)

        self.program = self.load.shaders(
            "bin/shaders/main.frag",
            "bin/shaders/main.vert"
        )

        self.main = self.winmgr.new_win("editor_ctx")

    def render(self):
        self.winmgr.render(self.main)
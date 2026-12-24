# Internal Libs

# External Libs

# Local Modules
from bin.pipeline.window.windows.editor_ctx import EditorCtx


class Win:
    def __init__(self, ctx):
        self.ctx = ctx

    def new_win(self, win):
        """Match the window to the desired new instance and create that window.
        (This is more for staging as indivdual window instances are stored in sperate scripts for more control)"""

        match win:
            case "editor_ctx":
                self.editor_ctx()
        

    # The main context to edit worlds and locations
    # THIS IS TWO SIDED, the main editor ctx also supports tab switching for the script editor
    def editor_ctx(self):
        self.editor_win = EditorCtx(self.ctx)

    def render(self, name):
        pass
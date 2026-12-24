# Internal Libs


# External Libs
import numpy as np
import moderngl

# Local Modules
from utils.tools import Load


class EditorCtx:
    def __init__(self, ctx):

        self.ctx = ctx

        # Module importation
        self.load = Load()
        self.load.config(self.ctx)

        self.program = self.load.shaders(
            "bin/pipeline/window/windows/shaders/win.vert",
            "bin/pipeline/window/windows/shaders/win.frag"
        )

        # VAO vertices in clip-space 
        # (must convert from screen coords for accurate translation)
        self.vertices = np.array([
            -1.0, -1.0, 0.0, 0.0,
             1.0, -1.0, 1.0, 0.0,
            -1.0,  1.0, 0.0, 1.0,
             1.0,  1.0, 1.0, 1.0,
        ], dtype='f4')

        self.vbo = self.ctx.buffer(
            self.vertices.tobytes()
        )

        self.vao = self.ctx.vertex_array(
            self.program,
            [(self.vbo, '2f 2f', 'in_pos', 'in_uv')] # trnasfer both fragment pos and uv coords
        )



    def render(self):
        self.vao.render(moderngl.TRIANGLE_STRIP)
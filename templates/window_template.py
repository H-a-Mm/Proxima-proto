# Internal Libs


# External Libs
import numpy as np
import moderngl

# Local Modules
from bin.main import monitor_height, monitor_width
from utils.tools import Load


class TemplateWin:
    def __init__(self, ctx):

        # Module importation
        self.load = Load()

        self.program = self.load.shaders(
            "RELITIVE/IMPORT/PATH/HERE.vert",
            "RELITIVE/IMPORT/PATH/HERE.frag"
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

        self.program["screen_height"].value = monitor_height
        self.program["screen_width"].value = monitor_width

    def render(self):
        self.vao.render(moderngl.TRIANGLE_STRIP)
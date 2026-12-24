# Internal Libs

# External Libs
import glfw
import moderngl
import ctypes

# Local Modules

MONITOR_WIDTH = ctypes.windll.user32.GetSystemMetrics(0)
MONITOR_HEIGHT = ctypes.windll.user32.GetSystemMetrics(1)

class Display:
    def __init__(self, name):
        if not glfw.init():
            raise RuntimeError("Failed to initialize GLFW")

        self.win = glfw.create_window(20, 20, name, None, None)

        if not self.win:
            glfw.terminate()
            raise RuntimeError("Failed to create window")

        self.monitor = glfw.get_primary_monitor()
        self.video_mode = glfw.get_video_mode(self.monitor)

        glfw.make_context_current(self.win)
        self.ctx = moderngl.create_context()

    def geometry(self, size, pos):
        width, height = map(int, size.split())
        x, y = map(int, pos.split())

        glfw.set_window_pos(self.win, x, y)
        glfw.set_window_size(self.win, width, height)

    def should_close(self):
        return glfw.window_should_close(self.win)
    
    def render_swap(self):
        glfw.swap_buffers(self.win)
        glfw.poll_events()

    def clear(self, r, g, b):
        self.ctx.clear(r, g, b)
    
    def terminate(self):
        glfw.destroy_window(self.win)
        glfw.terminate()

    def win_mode(self, win_mode):
        if win_mode == "FULLSCREEN":
            glfw.set_window_monitor(
                self.win,
                self.monitor,
                0, 0,
                self.video_mode.size.width,
                self.video_mode.size.height,
                self.video_mode.refresh_rate
            )

        elif win_mode == "BORDERLESS":
            glfw.set_window_attrib(self.win, glfw.DECORATED, glfw.FALSE)
            glfw.set_window_size(self.win, self.video_mode.size.width, self.video_mode.size.height)
        
            glfw.set_window_pos(self.win, 0, 0)
        
        else:
            raise RuntimeError("No valid arg supplied for 'win_mode' function, please supply a valid arg")

    
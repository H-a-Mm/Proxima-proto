# Internal Libs
import ctypes
import sys

# External Libs
import moderngl
import glfw

# Local Modules
from utils.logging import Log
from bin.pipeline.render.renderer import Renderer

monitor_width = ctypes.windll.user32.GetSystemMetrics(0)
monitor_height = ctypes.windll.user32.GetSystemMetrics(1)

class Main:
    def __init__(self):

        # INIT module classes
        self.log = Log()
        
        self.log.log_info("Main initialized")
        self.log.log_info("Log module initialized")
        self.log.log_debug("TESTING DEBUG SYSTEM, THIS IS A CONTROL TEST")
        
        if not glfw.init():
            self.log.log_critical_error("GLFW failed to initialize")
        
        # Crates a GLFW window
        self.window = glfw.create_window(monitor_width, monitor_height, "Hello World", None, None)
        if not self.window:
            glfw.terminate()
            self.log.log_critical_error("GLFW window failed to initialize")
        
        self.log.log_info("GLFW window initialized")
        
        # make glfw context and ModernGl context
        glfw.make_context_current(self.window)
        self.log.log_info("GLFW context made current")
        
        self.ctx = moderngl.create_context()
        self.log.log_info("ModernGL context initialized")
        
        self.ctx.enable(self.ctx.DEPTH_TEST)
        self.log.log_info("Depth testing enabled, writing ")
        
    def run(self):
        self.renderer = Renderer(self.ctx, self.window) # Requires all init args to init itself
        
        while not glfw.window_should_close(self.window):

            if glfw.get_key(self.window, glfw.KEY_ESCAPE): # input failsafe
                sys.exit()
                
            # render to the ctx
            self.renderer.render()
            
            glfw.swap_buffers(self.window)
            glfw.poll_events()
            
        sys.exit()

if __name__ == "__main__":
    runtime = Main()
    runtime.run()
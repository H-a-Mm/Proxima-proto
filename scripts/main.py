# This is a simple test of how this Poxima API will handle on the backend
# To keep the engine as simple as pssible while improving appliability I 
# Will create both a text based and GUI based engine and then have them
# interact for the final build. Think a pygame like text based API 
# controled via a GUI setup like godot. This will make scripting easier
# and the creation of GUI code wayyyyy easier
# 
# DO NOT FUCK WITH THIS CODE UNLESS YOU KNOW HOW TO USE IT!

from API.proxima import Proxima as prox

class Main:
    def __init__(self):

        self.prox = prox() # Init the lib

        self.win = self.prox.display("New Win") # name arg
        self.win.geometry("500 500", "500 500") # Size arg then pos

    def run(self):
        while not self.win.should_close():

            self.win.clear(0.0, 0.0, 0.0) # Clear moderngl context with specified RBG value
            self.win.render_swap() # swap buffers and poll events

        self.win.terminate()

if __name__ == "__main__":
    app = Main()
    app.run()
        
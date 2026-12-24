# internal libraries
import sys
from datetime import datetime, timezone

# external libraries

# local modules
 
class Log:
    """ Prints message logs to the console via the main.py script.

    The log includes the message type and the time it was printed. 
    """

    def timestamp(self):
        return datetime.now(timezone.utc).strftime("%H:%M:%S")

    def log_info(self, message):
        print(f"[{self.timestamp()}][INFO] {message}")

    def log_warn(self, message):
        print(f"[{self.timestamp()}][WARN] {message}")

    def log_error(self, message):
        print(f"[{self.timestamp()}][ERROR] {message}")

    def log_critical_error(self, message):
        print(f"[{self.timestamp()}][CRITICAL ERROR] {message}")
        sys.exit(1)

    def log_exit(self, message):
        print(f"[{self.timestamp()}][EXIT NOTE] {message}")
        print(f"[{self.timestamp()}][SHUTDOWN NOTE] program exitied, python shutdown")
        sys.exit(1)

    def log_debug(self, message):
        print(f"[{self.timestamp()}][DEBUG] {message}")
from pynicotine.pluginsystem import BasePlugin
import threading
import os


class Plugin(BasePlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.settings = {
            "port_file": os.environ.get("PORT_FORWARD_FILE", "/ports/port1"),
            "update_freq": 30
        }
        self.metasettings = {
            "port_file": {
                "description": "Location of the port forward file",
                "type": "file",
                "chooser": "file"
            },
            "update_freq": {
                "description": "File polling interval (seconds)",
                "type": "int",
                "minimum": 1
            }
        }

        self.log(f"Port file: {self.settings["port_file"]}")
        self.run_update_port()

    timer: threading.Timer

    def run_update_port(self):
        """This method will be called to perform the task and then reschedule itself."""
        self.update_port()

        self.timer = threading.Timer(self.settings["update_freq"], self.run_update_port)
        self.timer.start()

    def update_port(self):
        try:
            file = open(self.settings["port_file"])
            vpn_port = int(file.read())
        except Exception as e:
            self.log(f"Error reading port file: {str(e)}")
            return
        try:
            if self.config.sections["server"]["portrange"] == (vpn_port, vpn_port):
                return

            self.log(f"Updating listening port...")
            self.config.sections["server"]["portrange"] = (vpn_port, vpn_port)
            self.core.reconnect()
        except Exception as e:
            self.log("Could not access settings or configuration. Required Nicotine version is 3.3.7+ for method reconnect")
            self.log(e)
            return
        
        new_port_range = self.config.sections["server"]["portrange"]
        self.log(f"New port range is: {new_port_range}")
    
    def __del__(self):
        """Stop any pending scheduled tasks when the plugin is destroyed."""
        self.timer.cancel()
        pass

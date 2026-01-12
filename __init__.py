from pynicotine.pluginsystem import BasePlugin
import threading
import os

PORT_FILE = os.environ.get('PORT_FORWARD_FILE', '/ports/port1')

class Plugin(BasePlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.run_update_port()

    def run_update_port(self):
        """This method will be called to perform the task and then reschedule itself."""
        self.update_port()

        threading.Timer(30, self.run_update_port).start()

    def update_port(self):
        try:
            file = open(PORT_FILE)
            vpn_port = int(file.read())
        except Exception as e:
            self.log(f"Error fetching VPN port: {str(e)}")
            return
        try:
            if self.config.sections["server"]["portrange"] == (vpn_port, vpn_port):
                # self.log("Port has not changed, not updating")
                return

            self.config.sections["server"]["portrange"] = (vpn_port, vpn_port)
            self.core.reconnect()
        except Exception as e:
            self.log("Could not access settings or configuration. Required Nicotine version is 3.3.7+ for method reconnect")
            self.log(e)
            return
        
        new_port_range = self.config.sections["server"]["portrange"]
        self.log(f"New port range is: {new_port_range}, success")
    
    def __del__(self):
        """Stop any pending scheduled tasks when the plugin is destroyed."""
        # No direct way to stop `threading.Timer` once started, but we can ignore errors on destruction.
        pass

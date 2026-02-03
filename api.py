import os
import json
from logger import Logger, py_log, js_log
import color

APP_LOGGER = Logger(console_output=False)
SETTINGS_PATH = os.path.join(os.path.dirname(__file__), "settings.json")

class API:
    def __init__(self, window=None):
        self.window = window

    def set_settings(self, settings):
        py_log("api - set_settings")
        try:
            with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
                json.dump(settings, f, ensure_ascii=False, indent=2)
            py_log(f"settings saved: {SETTINGS_PATH}")
        except Exception as e:
            py_log(f"Error saving settings: {e}")

    def get_settings(self):
        py_log("api - get_settings")
        try:
            if not os.path.exists(SETTINGS_PATH):
                return {}
            with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            py_log(f"Error loading settings: {e}")
            return {}

    def log(self, msg):
        js_log(msg)

    def exit(self):
        py_log("api - exit")
        if self.window:
            try:
                self.window.destroy()
                py_log("'window' can be closed!")
            except Exception as e:
                py_log(f"Error closing window: {e}")
            self.window = None
        else:
            py_log("'window' cannot be closed!")

    def back(self):
        py_log("api - back")

    def settings(self):
        py_log("api - settings")

    def random_gen(self):
        py_log("api - random_gen")

    def creativ_tools(self):
        py_log("api - creativ_tools")

    def organization(self):
        py_log("api - organization")

    def technology(self):
        py_log("api - technology")
    
    def games(self):
        py_log("api - games")

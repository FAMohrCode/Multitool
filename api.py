import os
import json
from logger import Logger, py_log, js_log, js_error
import color
from fetch_names import create_names_file

APP_LOGGER = Logger(console_output=False)
SETTINGS_PATH = os.path.join(os.path.dirname(__file__), "settings.json")

class API:
    def __init__(self, window=None):
        self.window = window

    def get_first_names(self):
            py_log("api - get_first_names")
            
            try:
                with open(os.path.join(os.path.dirname(__file__), "names.json"), "r", encoding="utf-8") as f:
                    data = json.load(f)
                    first_names = data.get("first_names", [])
            except (FileNotFoundError, json.JSONDecodeError):
                py_log("names.json not found or invalid, creating it …")
                create_names_file()  # deine Funktion, die names.json erstellt
                with open(os.path.join(os.path.dirname(__file__), "names.json"), "r", encoding="utf-8") as f:
                    data = json.load(f)
                    first_names = data.get("first_names", [])

            return first_names

    def get_last_names(self):
        py_log("api - get_last_names")
        
        try:
            with open(os.path.join(os.path.dirname(__file__), "names.json"), "r", encoding="utf-8") as f:
                data = json.load(f)
                last_names = data.get("last_names", [])
        except (FileNotFoundError, json.JSONDecodeError):
            py_log("names.json not found or invalid, creating it …")
            create_names_file()
            with open(os.path.join(os.path.dirname(__file__), "names.json"), "r", encoding="utf-8") as f:
                data = json.load(f)
                last_names = data.get("last_names", [])

        return last_names
    
    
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

    def error(self, msg):
        js_error(msg)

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
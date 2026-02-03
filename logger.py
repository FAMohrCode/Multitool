import datetime
import color
import os

class Logger:
    def __init__(self, logfile="app.log", console_output=True):
        self.logfile = logfile
        self.console_output = console_output

        # Datei erstellen, falls sie nicht existiert
        if not os.path.exists(self.logfile):
            with open(self.logfile, 'w', encoding='utf-8') as f:
                f.write("=== Log-Data ===\n")

    def _write(self, message, level, source):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        source = source.upper()  # Quelle groß schreiben
        formatted = f"[{now}] [{level}] [{source}] {message}\n"

        # In Datei schreiben
        with open(self.logfile, 'a', encoding='utf-8') as f:
            f.write(formatted)

        # Optional in Konsole ausgeben
        if self.console_output:
            print(formatted, end="")

    # Standard Log
    def log(self, message, source="PY"):
        self._write(message, "INFO", source)

    # Fehler Log
    def error(self, message, source="PY"):
        self._write(message, "ERROR", source)

    # Du kannst hier noch weitere Logarten hinzufügen, z.B. WARNING
    def warning(self, message, source="PY"):
        self._write(message, "WARNING", source)

APP_LOGGER = Logger(console_output=False)

def py_log(msg):
    print(f"{color.GREY}[{color.BLUE}PY{color.GREY} - Log]: {color.ORANGE}{msg}{color.RESET}")
    APP_LOGGER.log(msg)

def js_log(msg):
        print(f"{color.GREY}[{color.YELLOW}JS{color.GREY} - Log]: {color.ORANGE}{msg}{color.RESET}")
        APP_LOGGER.log(msg, "JS")

def js_error(msg):
        print(f"{color.GREY}[{color.YELLOW}JS{color.GREY} - Error]: {color.RED}{msg}{color.RESET}")
        APP_LOGGER.error(msg, "JS")
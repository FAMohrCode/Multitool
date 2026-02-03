import os
import webview
from logger import Logger, py_log
from api import API

# Suppress Qt WebChannel warning before any Qt/WebView init
os.environ["QT_LOGGING_RULES"] = "qt.webchannel.warning=false"

APP_LOGGER = Logger(console_output=False)
window = None
api = API()

def start():
    global window, api
    py_log("'window' is starting...!")
    html_file = os.path.join(os.path.dirname(__file__), "ui", "index.html")

    window = webview.create_window(
        "Multitool",
        html_file,
        width=1200,
        height=700,
        js_api=api
    )
    api.window = window

    webview.start(gui='qt')

    py_log("'window' is closed!")


if __name__ == "__main__":
    start()
    py_log("end")
    os._exit(0)

import os
import sys
import webview


def resource(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


FIT_WINDOW = (
    "var s=document.createElement('style');"
    "s.textContent='.title{display:none}body{padding:0}"
    ".win{max-width:none;border:0;border-radius:0;min-height:100vh}';"
    "document.head.appendChild(s);"
)


def main():
    window = webview.create_window(
        "EBK Tweaking Software",
        resource("index.html"),
        width=1180,
        height=760,
        min_size=(900, 620),
        background_color="#000000",
    )
    window.events.loaded += lambda: window.evaluate_js(FIT_WINDOW)
    webview.start()


if __name__ == "__main__":
    main()

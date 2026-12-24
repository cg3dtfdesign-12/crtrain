#!/usr/bin/env python3
import os
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit2', '4.1')
from gi.repository import Gtk, WebKit2

class CRTrainApp(Gtk.Window):
    def __init__(self):
        super().__init__(title="CRTrain")
        self.set_default_size(460, 820)
        self.set_position(Gtk.WindowPosition.CENTER)

        webview = WebKit2.WebView()
        settings = webview.get_settings()
        settings.set_enable_webaudio(True)
        settings.set_allow_file_access_from_file_urls(True)
        settings.set_allow_universal_access_from_file_urls(True)

        base_dir = os.path.dirname(os.path.abspath(__file__))
        index_path = os.path.join(base_dir, "index.html")
        webview.load_uri(f"file://{index_path}")

        self.add(webview)
        self.connect("destroy", Gtk.main_quit)

if __name__ == "__main__":
    app = CRTrainApp()
    app.show_all()
    Gtk.main()


from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock
import os

class MainApp(App):
    def build(self):
        Clock.schedule_once(self.open_webview, 0)
        return Widget()

    def open_webview(self, dt):
        from jnius import autoclass
        from android.runnable import run_on_ui_thread

        @run_on_ui_thread
        def create():
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            WebView = autoclass("android.webkit.WebView")
            activity = PythonActivity.mActivity
            webview = WebView(activity)
            settings = webview.getSettings()
            settings.setJavaScriptEnabled(True)
            settings.setDomStorageEnabled(True)
            path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "index.html"
            )
            webview.loadUrl("file://" + path)
            activity.setContentView(webview)

        create()

if __name__ == "__main__":
    MainApp().run()
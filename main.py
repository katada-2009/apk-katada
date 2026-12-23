from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Line
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.core.text import Label as CoreLabel
import random

Window.clearcolor = (1, 1, 1, 1)

class Game(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.reset()
        Clock.schedule_interval(self.update, 1/60)
        Window.bind(on_key_down=self.key)

    def reset(self):
        self.dino_y = 0
        self.vel = 0
        self.obstacles = []
        self.score = 0
        self.speed = 420
        self.spawn = 1.2
        self.over = False
        self.leg = 0

    def key(self, win, key, *a):
        if key == 32:
            self.tap()

    def on_touch_down(self, touch):
        self.tap()
        return True

    def tap(self):
        if self.over:
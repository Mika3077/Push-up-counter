import json
import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class CounterApp(App):

    def build(self):
        self.x = self.load_x()

        layout = BoxLayout(
            orientation="vertical",
            spacing=25,
            padding=[30, 60, 30, 60]
        )

        layout.canvas.before.clear()

        with layout.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(0.08, 0.10, 0.16, 1)
            self.background = Rectangle(
                pos=layout.pos,
                size=layout.size
            )

        layout.bind(
            pos=self.update_background,
            size=self.update_background
        )

        # Überschrift
        title = Label(
            text="PUSH-UP COUNTER",
            font_size="25sp",
            bold=True,
            color=(0, 0.7, 1, 1),
            size_hint=(1, 0.8)
        )

        # Counter-Anzeige
        self.result_label = Label(
            text=str(self.x),
            font_size="85sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, 2)
        )

        subtitle = Label(
            text="Deine Push-ups",
            font_size="20sp",
            color=(0.65, 0.7, 0.8, 1),
            size_hint=(1, 0.6)
        )

        # Counter-Button
        self.counter_button = Button(
            text="+1",
            font_size="32sp",
            bold=True,
            size_hint=(1, None),
            height=110,
            background_normal="",
            background_color=(0, 0.55, 0.9, 1),
            color=(1, 1, 1, 1)
        )

        self.counter_button.bind(
            on_release=self.test_start
        )

        # Reset-Button
        self.reset_button = Button(
            text="Counter zurücksetzen",
            font_size="18sp",
            size_hint=(1, None),
            height=65,
            background_normal="",
            background_color=(0.25, 0.28, 0.36, 1),
            color=(1, 1, 1, 1)
        )

        self.reset_button.bind(
            on_release=self.reset_counter
        )

        layout.add_widget(title)
        layout.add_widget(self.result_label)
        layout.add_widget(subtitle)
        layout.add_widget(self.counter_button)
        layout.add_widget(self.reset_button)

        return layout

    def update_background(self, instance, value):
        self.background.pos = instance.pos
        self.background.size = instance.size

    def get_state_file(self):
        os.makedirs(self.user_data_dir, exist_ok=True)
        return os.path.join(self.user_data_dir, "counter.json")

    def load_x(self):
        try:
            with open(self.get_state_file(), "r", encoding="utf-8") as state_file:
                state = json.load(state_file)
                return int(state.get("x", 0))
        except (OSError, json.JSONDecodeError, TypeError, ValueError):
            return 0

    def save_x(self):
        with open(self.get_state_file(), "w", encoding="utf-8") as state_file:
            json.dump({"x": self.x}, state_file)

    def test_start(self, _button):
        self.x += 1
        self.result_label.text = str(self.x)
        self.save_x()

    def reset_counter(self, _button):
        self.x = 0
        self.result_label.text = "0"
        self.save_x()

    def on_stop(self):
        self.save_x()


if __name__ == "__main__":
    CounterApp().run()

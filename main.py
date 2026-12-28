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
            spacing=20,
            padding=40,
        )

        self.result_label = Label(
            text=f"Test {self.x}",
            font_size="28sp",
        )

        self.counter_button = Button(
            text="Test",
            size_hint=(None, None),
            size=(220, 70),
        )
        self.counter_button.bind(on_release=self.test_start)

        layout.add_widget(Label())
        layout.add_widget(self.result_label)
        layout.add_widget(self.counter_button)
        layout.add_widget(Label())
        return layout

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
        self.result_label.text = f"Test {self.x}"
        self.save_x()

    def on_stop(self):
        self.save_x()


if __name__ == "__main__":
    CounterApp().run()

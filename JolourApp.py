import random
from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget


class RoundedBox(BoxLayout):
    def __init__(self, fill_color=(0.12, 0.12, 0.12, 1), border_color=(0.85, 0.85, 0.85, 1), radius=22, **kwargs):
        super().__init__(**kwargs)
        self.fill_color = fill_color
        self.border_color = border_color
        self.radius = radius

        with self.canvas.before:
            self.bg_color_inst = Color(*self.fill_color)
            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[self.radius])
            self.line_color_inst = Color(*self.border_color)
            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self.radius), width=1.5)

        self.bind(pos=self._update_canvas, size=self._update_canvas)

    def _update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, self.radius)

    def set_fill_color(self, rgba):
        self.bg_color_inst.rgba = rgba


class StyledButton(Button):
    """A rounded dark gray button with a light outline and press depth."""
    def __init__(self, radius=22, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (0.95, 0.95, 0.95, 1)
        self.radius = radius

        with self.canvas.before:
            self.bg_color_inst = Color(0.12, 0.12, 0.12, 1)
            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[self.radius])
            self.line_color_inst = Color(0.85, 0.85, 0.85, 1)
            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, self.radius), width=1.5)

        self.bind(pos=self._update_canvas, size=self._update_canvas, state=self._update_state)

    def _update_canvas(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, self.radius)

    def _update_state(self, instance, value):
        if value == "down":
            self.bg_color_inst.rgba = (0.22, 0.22, 0.22, 1)
        else:
            self.bg_color_inst.rgba = (0.12, 0.12, 0.12, 1)


class JolourApp(App):
    def build(self):
        self.dark_bg = (0.08, 0.08, 0.08, 1)
        self.default_box_color = (0.12, 0.12, 0.12, 1)
        self.dark_gold = (0.38, 0.29, 0.07, 1)
        self.dark_silver = (0.26, 0.28, 0.30, 1)

        Window.clearcolor = self.dark_bg
        self.sm = ScreenManager()

        screen1 = Screen(name="color_screen")
        screen1_wrapper = BoxLayout(orientation="vertical", padding=[60, 45])
        TheColourAndTheShapesFF = BoxLayout(orientation="vertical", spacing=20)

        top_row = BoxLayout(orientation="horizontal", size_hint_y=0.5, spacing=25)
        info_box = RoundedBox(padding=20, size_hint_x=0.6, radius=30)
        self.MessageMan = TextInput(
            text="Click for a random colour",
            readonly=True,
            font_size=22,
            background_normal="",
            background_active="",
            background_color=(0, 0, 0, 0),
            foreground_color=(0.95, 0.95, 0.95, 1),
            cursor_color=(0, 0, 0, 0),
        )
        info_box.add_widget(self.MessageMan)

        self.UnblurredColorBox = RoundedBox(fill_color=(0.15, 0.15, 0.15, 1), size_hint_x=0.38, radius=28)
        top_row.add_widget(info_box)
        top_row.add_widget(self.UnblurredColorBox)

        mid_row = BoxLayout(orientation="horizontal", size_hint_y=0.28)
        mid_row.add_widget(Widget(size_hint_x=0.09))
        TheButtonSebLowe = StyledButton(text="New color", font_size=20, size_hint_x=0.82, radius=28)
        TheButtonSebLowe.bind(on_release=self.RulerOfEverything)
        mid_row.add_widget(TheButtonSebLowe)
        mid_row.add_widget(Widget(size_hint_x=0.09))

        bottom_row = BoxLayout(orientation="horizontal", size_hint_y=0.14)
        bottom_row.add_widget(Widget(size_hint_x=0.275))
        SwapButton = StyledButton(text="underground", font_size=16, size_hint_x=0.45, radius=18)
        SwapButton.bind(on_release=self.go_to_test)
        bottom_row.add_widget(SwapButton)
        bottom_row.add_widget(Widget(size_hint_x=0.275))

        TheColourAndTheShapesFF.add_widget(top_row)
        TheColourAndTheShapesFF.add_widget(mid_row)
        TheColourAndTheShapesFF.add_widget(bottom_row)
        screen1_wrapper.add_widget(TheColourAndTheShapesFF)
        screen1.add_widget(screen1_wrapper)

        screen2 = Screen(name="test_screen")
        test_layout = BoxLayout(orientation="vertical", padding=30, spacing=20)

        games_row = BoxLayout(orientation="horizontal", spacing=25, size_hint_y=0.82)

        self.coin_box = RoundedBox(orientation="vertical", padding=20, spacing=15, radius=28)
        self.coin_label = Label(text="FLIP", font_size="32sp", bold=True)
        flip_btn = StyledButton(text="Flip Coin", font_size=18, size_hint_y=0.35, radius=20)
        flip_btn.bind(on_release=self.flip_coin)
        self.coin_box.add_widget(self.coin_label)
        self.coin_box.add_widget(flip_btn)

        self.slot_box = RoundedBox(orientation="vertical", padding=20, spacing=15, radius=28)
        self.slot_label = Label(text="[ 7 | 7 | 7 ]", font_size="32sp", bold=True)
        self.slot_status = Label(text="Spin to play", font_size="16sp", color=(0.7, 0.7, 0.7, 1), size_hint_y=0.25)
        spin_btn = StyledButton(text="Spin", font_size=18, size_hint_y=0.35, radius=20)
        spin_btn.bind(on_release=self.spin_slots)
        self.slot_box.add_widget(self.slot_label)
        self.slot_box.add_widget(self.slot_status)
        self.slot_box.add_widget(spin_btn)

        games_row.add_widget(self.coin_box)
        games_row.add_widget(self.slot_box)

        back_row = BoxLayout(orientation="horizontal", size_hint_y=0.18, padding=[0, 5])
        back_row.add_widget(Widget(size_hint_x=0.25))
        back_button = StyledButton(text="Back to Colors", font_size=16, size_hint_x=0.5, radius=22)
        back_button.bind(on_release=self.go_to_colors)
        back_row.add_widget(back_button)
        back_row.add_widget(Widget(size_hint_x=0.25))

        test_layout.add_widget(games_row)
        test_layout.add_widget(back_row)
        screen2.add_widget(test_layout)

        self.sm.add_widget(screen1)
        self.sm.add_widget(screen2)
        return self.sm

    def RulerOfEverything(self, Weezer):
        RedAlbum = BreakingTheGirlRedHotChillyPeppers = random.randint(0, 255)
        GreenAlbum = StandByTheBrilliantGreen = random.randint(0, 255)
        BLueAlbum = BlueHairTvGirl = random.randint(0, 255)
        r, g, b = RedAlbum / 255.0, GreenAlbum / 255.0, BLueAlbum / 255.0
        self.MessageMan.text = (
            f"#{BreakingTheGirlRedHotChillyPeppers:02X}{StandByTheBrilliantGreen:02X}{BlueHairTvGirl:02X}\n"
            f"rgb({BreakingTheGirlRedHotChillyPeppers}, {StandByTheBrilliantGreen}, {BlueHairTvGirl})"
        )
        self.UnblurredColorBox.set_fill_color((r, g, b, 1))
        self.dark_bg = (r * 0.3, g * 0.3, b * 0.3, 1)
        Window.clearcolor = self.dark_bg

    def flip_coin(self, instance):
        result = random.choice(["HEADS", "TAILS"])
        self.coin_label.text = result
        if result == "HEADS":
            self.coin_box.set_fill_color(self.dark_gold)
        else:
            self.coin_box.set_fill_color(self.dark_silver)

    def spin_slots(self, instance):
        symbols = ["7", "$", "*", "@"]
        reels = [random.choice(symbols) for _ in range(3)]
        self.slot_label.text = f"[ {reels[0]} | {reels[1]} | {reels[2]} ]"

        if reels[0] == reels[1] == reels[2]:
            self.slot_status.text = "JACKPOT!"
            self.slot_status.color = (1, 0.88, 0.35, 1)
            self.slot_box.set_fill_color(self.dark_gold)
        else:
            self.slot_status.text = "Try again"
            self.slot_status.color = (0.7, 0.7, 0.7, 1)
            self.slot_box.set_fill_color(self.default_box_color)

    def go_to_test(self, instance):
        Window.clearcolor = (0.05, 0.05, 0.05, 1)
        self.sm.transition.direction = "up"
        self.sm.current = "test_screen"

    def go_to_colors(self, instance):
        Window.clearcolor = self.dark_bg
        self.sm.transition.direction = "down"
        self.sm.current = "color_screen"


JolourApp().run()
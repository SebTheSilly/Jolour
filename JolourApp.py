import random
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class JolourApp(App):
    def build(self):
        AbstinentPara = AnchorLayout()
        TheColourAndTheShapesFF = BoxLayout(orientation="vertical", size_hint=(0.8, 0.7), spacing=15)
            
        self.MessageMan = TextInput(text="Click for a random colour", readonly=True, font_size=24)
            
        TheButtonSebLowe = Button(text="New color", background_normal="", background_color=(0.5, 0.5, 0.5, 1))
        TheButtonSebLowe.bind(on_release=self.RulerOfEverything)
            
        TheColourAndTheShapesFF.add_widget(self.MessageMan)
        TheColourAndTheShapesFF.add_widget(TheButtonSebLowe)
        AbstinentPara.add_widget(TheColourAndTheShapesFF)
        return AbstinentPara

    def RulerOfEverything(self, Weezer):
        RedAlbum = BreakingTheGirlRedHotChillyPeppers = random.randint(0, 255)
        GreenAlbum = StandByTheBrilliantGreen = random.randint(0, 255)
        BLueAlbum = BlueHairTvGirl = random.randint(0, 255)

        self.MessageMan.text = f"#{BreakingTheGirlRedHotChillyPeppers:02X}{StandByTheBrilliantGreen:02X}{BlueHairTvGirl:02X}\nrgb({BreakingTheGirlRedHotChillyPeppers}, {StandByTheBrilliantGreen}, {BlueHairTvGirl})"
        Window.clearcolor = (RedAlbum / 255, GreenAlbum / 255, BLueAlbum / 255, 1)

JolourApp().run()

# I made everything into song names or their authors in a lot of ways its funny and also the def ruler of everything was done tice so i wouldnt need to rewrite line 29
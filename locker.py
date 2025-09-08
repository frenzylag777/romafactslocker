from kivy.app import App
from kivy.uix.image import Image
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.core.window import Window


class LockerApp(App):
    def build(self):
        # Фуллскрин
        Window.fullscreen = 'auto'
        Window.show_cursor = False

        # Загружаем картинку
        self.img = Image(source="image.png", allow_stretch=True, keep_ratio=False)

        # Загружаем музыку
        self.sound = SoundLoader.load("music.mp3")
        if self.sound:
            self.sound.play()
            # Проверять конец музыки
            Clock.schedule_interval(self.check_music_end, 1)

        return self.img

    def check_music_end(self, dt):
        if not self.sound.state == "play":
            self.stop()


if __name__ == "__main__":
    LockerApp().run()
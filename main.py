import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class AudioPlayerSwag(App):
    def build(self): #основная прилажуха
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        self.status = Label(text='Трек не выбран', font_size=20)
        play_btn = Button(text='▶ Play', size_hint=(1, 0.3))
        play_btn.bind(on_press=self.on_play)
        layout.add_widget(self.status)
        layout.add_widget(play_btn)
        return layout

    def on_play(self, instance): #при нажатии кнопки ?
        self.status.text = 'Играет: demo.mp3'

if __name__=='__main__':
    AudioPlayerSwag().run()
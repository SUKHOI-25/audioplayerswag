from kivy.app import App
from kivy.uix.button import Button
from kivy.metrics import dp

from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen


class TrackItem(Button): #база для кнопки
    def refresh_view_attrs(self, rv, index, data):
        self.text = data.get('text', '')
        return super().refresh_view_attrs(self, rv, index, data)


class TrackList(RecycleView): #layout recyclebox
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = RecycleBoxLayout(
            orientation='vertical',
            default_size=(None, dp(50)),
            default_size_hint=(1, None), #ширина на весь экран
            size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter('height'))
        self.add_widget(layout)
        self.viewclass=TrackItem
        self.data=[{'text':f'Track№{i}'} for i in range(1,1001)]


class FirstScreenList(Screen): #первый экран (почему нельзя объеденить recycleboxlayout и это? из за разных входных?)
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.track_layout = TrackList() #список переносится на экран первый
        self.add_widget(self.track_layout)


class AudioPlayerSWAGApp(App): # приложение само:)
    def build(self):
        screenM=ScreenManager() #создание общей коробки для экранов
        screenFirst = FirstScreenList(name='layout_first')
        screenM.add_widget(screenFirst)
        
        return screenM


if __name__=='__main__':
    AudioPlayerSWAGApp().run()
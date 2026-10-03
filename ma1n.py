from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.metrics import dp

from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.screenmanager import ScreenManager, Screen


class MainPlayerZone(AnchorLayout): # основной экран
    def __init__(self, **kwargs):
        kwargs.setdefault('anchor_x', 'center')
        kwargs.setdefault('anchor_y', 'top') # позиции
        super().__init__(**kwargs)

        self.add_widget(Image( # первая часть экрана
            source='assets/def_images/dark_gray.png',
            size_hint=(1, 0.15), # 10% высоты родителя
            allow_stretch=True, # вписывает с сохранением пропорций, по бокам/сверху пусто
            keep_ratio=False,
        ))


class SecondScreenList(Screen): # экран два что берет значение анхор лайаута
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_widget(MainPlayerZone())


class TrackItem(RecycleDataViewBehavior, Button): #база для кнопки
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(on_press=self.switch_to_mainzone_screen)

    def refresh_view_attrs(self, rv, index, data): # аргументы треков
        super().refresh_view_attrs(rv, index, data)
        self.text = data.get('text', '')

    def switch_to_mainzone_screen(self, instance): # переключатель экрана
        App.get_running_app().root.current = 'layout_second'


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
        screenSecond = SecondScreenList(name='layout_second')
        screenM.add_widget(screenFirst)
        screenM.add_widget(screenSecond)
        
        return screenM


if __name__=='__main__':
    AudioPlayerSWAGApp().run()
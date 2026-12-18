from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.graphics import Color, Ellipse
from kivy.metrics import dp
from kivy.core.window import Window

from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.widget import Widget


class TopThingMainPlayerZone(AnchorLayout): # вергняя хуйня
    def __init__(self, **kwargs):
        kwargs.setdefault('anchor_x', 'center')
        kwargs.setdefault('anchor_y', 'top') # позиции
        super().__init__(**kwargs)

        self.add_widget(Image( # первая часть экрана
            source='assets/def_images/dark_gray.png',
            size_hint=(1, 1),
            fit_mode='fill',
        ))

class BasicInfo(BoxLayout):
    def __init__(self, **kwargs):
        kwargs.setdefault('orientation', 'horizontal')
        kwargs.setdefault('padding', dp(10))
        kwargs.setdefault('spacing', dp(10))
        super().__init__(**kwargs)
        
        self.add_widget(Image(
            source='assets/def_images/gray.png', 
            size_hint=(0.5,1),
            fit_mode='fill',
        ))

        text_box = BoxLayout(orientation='vertical', size_hint_x=0.5)

        self.title = Label(text="Nothing is playing...", font_size=dp(16))
        self.author = Label(text='Nobody is author', font_size=dp(16))
        
        text_box.add_widget(self.title)
        text_box.add_widget(self.author)

        self.add_widget(text_box)
    def show_track(self, name):
        self.title.text = f'{name} is playing rn'

class RoundPlayButton(ButtonBehavior,Widget):
    SIZE_FRACTION = 0.15

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (None,None)

        side = min(Window.width, Window.height) * self.SIZE_FRACTION
        self.size = (side, side) # width and height
        
        with self.canvas.before: # opens to draw ig
            self._color = Color(1, 1, 1, 1) # color of the roundbutton
            self._ellipse = Ellipse(pos=self.pos, size=self.size)

        self._label = Label(
            text="play",
            color=(0,0,0,1),
            font_size=side * 0.25,
            pos=self.pos,
            size=self.size,
            halign="center",
            valign="middle",
        )

        self._label.bind(size=lambda l, s: setattr(l, 'text_size', s))
        self.add_widget(self._label)

        self.bind(pos=self._update,size=self._update)
        Window.bind(size=self._on_window_resize)

    def _on_window_resize(self, *args):
        side = min(Window.width, Window.height) * self.SIZE_FRACTION
        self.size = (side, side)
        self._label.font_size = side * 0.5

    def _update(self, *args):
        self._ellipse.pos = self.pos
        self._ellipse.size = self.size
        self._label.pos = self.pos
        self._label.size = self.size

class SecondScreenList(Screen): # экран два (основной) что берет значение анхор лайаута
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(
            orientation='vertical',
            padding=[dp(5), dp(5), dp(5), dp(5)], # left, top, right, bottom
            spacing=dp(5),
            ) # для расстановки объектов нормальной промежуточный лайаут
        
        # screen percentages
        self.top_zone = TopThingMainPlayerZone(size_hint_y=0.15)
        self.basiciformation = BasicInfo(size_hint_y=0.4)

        self.controls_area = AnchorLayout(
            anchor_x='center',
            anchor_y='center',
            size_hint_y=0.45,
        )
        
        self.btn = RoundPlayButton()
        self.controls_area.add_widget(self.btn)

        root.add_widget(self.top_zone)
        root.add_widget(self.basiciformation)
        root.add_widget(self.controls_area)
        
        self.add_widget(root)

    def on_pre_enter(self, *args): # в момент перехода на второй 
        #экран подтянуть актуальное имя трека и показать его
        app = App.get_running_app()
        self.basiciformation.show_track(getattr(app, 'current_track', '-'))


class TrackItem(RecycleDataViewBehavior, Button): #база для кнопки
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(on_press=self.switch_to_mainzone_screen)

    def refresh_view_attrs(self, rv, index, data): # аргументы треков
        super().refresh_view_attrs(rv, index, data)
        self.text = data.get('text', '')

    def switch_to_mainzone_screen(self, instance): # переключатель экрана
        app = App.get_running_app()
        app.current_track = self.text
        app.root.current = 'layout_second' # root это атрибут приложения возвращет билд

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

from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.metrics import dp


from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen


class TrackButton(RecycleDataViewBehavior, Button):
    def refresh_view_attrs(self, rv, index, data):
        print('refresh called:', index, data)
        self.text = data.get('text', '')
        return super().refresh_view_attrs(rv, index, data)


class TrackList(RecycleView): #это лайаут списка треков для первого экрана
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        #каждая строка - кнопка (шаблон)
        
        self.viewclass = TrackButton


        grid = RecycleBoxLayout(
            orientation='vertical',
            default_size=(None, dp(40)), #высота строки 40 пикселей
            default_size_hint=(1, None), #ширина на весь экран
            size_hint_y=None,
            height=1000 * dp(40), 
        )

        #grid.bind(minimum_height=grid.setter('height'))

        self.add_widget(grid) 
        self.layout_manager = grid

        self.data = [{'text':f'Audio track №{i}'} for i in range(1000)]

        print('data:', len(self.data))
        print('grid size:', grid.size, 'height:', grid.height)
        print('RV size:', self.size)
        print('grid parent:', grid.parent)
        print('grid parent size:', grid.parent.size if grid.parent else None)
        print('grid minimum_height:', grid.minimum_height)
        print('grid size_hint_x:', grid.size_hint_x, 'size_hint_y:', grid.size_hint_y)


class FirstScreenList(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.track_layout = TrackList() #список переносится на экран первый
        self.add_widget(self.track_layout)


class AudioPlayerSwagApp(App):
    def build(self): #основная прилажуха
        
        screenM=ScreenManager() #создание общей коробки для экранов
        screenFirst = FirstScreenList(name='layout_first')
        screenM.add_widget(screenFirst)

        return screenM

if __name__=='__main__':
    AudioPlayerSwagApp().run()
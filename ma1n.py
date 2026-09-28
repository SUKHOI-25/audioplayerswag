from kivy.app import App
from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.button import Button
from kivy.metrics import dp

class TrackItem(Button):
    def refresh_view_attrs(self, rv, index, data):
        self.text = data.get('text', '')
        return super().refresh_view_attrs(self, rv, index, data)

#коммит проверка на гитигнор венва

class TrackList(RecycleView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = RecycleBoxLayout(
            orientation='vertical',
            default_size=(None, dp(50)),
            size_hint_y=None
        )
        layout.bind(minimum_height=layout.setter('height'))
        self.add_widget(layout)
        self.viewclass=TrackItem
        self.data=[{'text':f'Track№'} for i in range(1,1001)]


class PlayerApp(App):
    def build(self):
        return TrackList()


if __name__=='__main__':
    PlayerApp().run()
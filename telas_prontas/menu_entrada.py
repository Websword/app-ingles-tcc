from kivy.app import App
from kivy.metrics import dp
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.screenmanager import  Screen

class Menu_inicial(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs) 

        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        self.titulo = Label(text= "Ingles app")
        self.butao_iniciar = Button(text= "começar")

        self.butao_iniciar.bind(
            on_press=self.ir_para_questoes
        )


        
        self.layout.add_widget(self.titulo)
        self.layout.add_widget(self.butao_iniciar)
        self.add_widget(self.layout)

    def ir_para_questoes(self, _):
        self.manager.current = 'aula'
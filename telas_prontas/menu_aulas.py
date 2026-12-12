from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.screenmanager import  Screen


aulas = ["frutas","Cumprimentos"]

class menu_aula(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs) 

        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        for index in range(len(aulas)):
            bt = Button(text=aulas[index])
            bt.bind(on_press= lambda _, i=index: self.abrir_questão(i))
            self.layout.add_widget(bt)


        self.bt_retorno = Button(text= "menu principal")
        self.bt_retorno.bind(on_press=  self.menu_principal)
        self.layout.add_widget(self.bt_retorno)

        self.add_widget(self.layout)

    def abrir_questão(self,numero):
        atual = self.manager.get_screen("quiz")
        atual.carregar_questao(numero,0)
        self.manager.current = "quiz"

    def menu_principal(self, _):
        self.manager.current = 'home'

from telas_prontas.multipla_escolha_palavra import tela_quiz as tq
from telas_prontas.menu_transcrever_texto import Fala_Transcrever as ft
from telas_prontas.organizar_frase import Organizar_a_frase as of
from telas_prontas.menu_aulas import menu_aula as ma
from telas_prontas.menu_entrada import Menu_inicial as mi


from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen


class MeuApp(App):

    def build(self):

        gerenciador = ScreenManager()
        gerenciador.add_widget(mi(name='home'))
        gerenciador.add_widget(ma(name='aula'))
        gerenciador.add_widget(tq(name='quiz'))
        gerenciador.add_widget(ft(name='falar'))
        gerenciador.add_widget(of(name='organizar'))
        return gerenciador


MeuApp().run()
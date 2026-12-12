import random

from kivy.app import App
from kivy.uix.screenmanager import  Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup

from kivy.uix.label import Label
from kivy.uix.button import Button

from dados.dados_salvos import dados_questoes

from telas_prontas.popup_proxima_questão import abrir_popup

def make_one_use_button(resp, text, callback):
    btn = Button(
        text=text
    )

    def on_click(instance):
        instance.disabled = True
        if text == resp:
            instance.disabled_color = (0,1,0,1)
        else:
            instance.disabled_color = (1,0,0,1)
        callback(instance)

    btn.bind(on_release=on_click)
    return btn



class tela_quiz(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        self.add_widget(self.layout)

    def carregar_questao(self, index,questao):
        self.layout.clear_widgets()

        self.lista_np = dados_questoes[index]

        self.index = index

        self.questao = questao

        random.shuffle(self.lista_np)

        lista_opcoes = self.lista_np[:4]

        resposta = random.choice(lista_opcoes)

        pergunta = resposta[1]

        self.resposta = resposta[0]



        self.texto = Label(text = f"Como se diz {pergunta} em inglês")
        self.tamanho_lista = len(lista_opcoes) 
        self.lista_misturada = lista_opcoes
        self.quantidade_colunas = int(self.tamanho_lista  ** 0.5 +0.99)
        self.caixa_de_opcoes = GridLayout(
            cols= self.quantidade_colunas,
            spacing=10
        )
        for p in range(self.tamanho_lista):
            self.caixa_de_opcoes.add_widget(make_one_use_button(self.resposta, lista_opcoes[p][0], lambda _, answer=lista_opcoes[p][0]: self.checar_resposta(answer)))


        self.layout.add_widget(self.texto)
        self.layout.add_widget(self.caixa_de_opcoes)


    def checar_resposta(self, indice):
        if indice == self.resposta:
            abrir_popup(self.manager, self.index, self.questao)
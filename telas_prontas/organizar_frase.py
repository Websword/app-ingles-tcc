from kivy.app import App
from kivy.metrics import dp
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.screenmanager import  Screen
import random

from dados.dados_salvos import dados_frases

from telas_prontas.popup_proxima_questão import abrir_popup

class Organizar_a_frase(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )
        self.add_widget(self.layout)

    def carregar_questao(self, index, questao):

        self.layout.clear_widgets()

        self.lista_frases = dados_frases[index]

        self.index = index

        self.questao = questao

        self.lista_frases = random.choice(self.lista_frases)

        self.resposta = self.lista_frases[0].split(" ")

        self.tamanho_lista = len(self.resposta)
        self.proporcao_texto = (1, 0.25)
        self.cima_lista = [" " for _ in range(self.tamanho_lista)]
        self.pos_cima = 0
        self.pos_baixo = self.tamanho_lista
        self.baixo_lista = self.resposta.copy()
        random.shuffle(self.baixo_lista)

        self.box_cima = StackLayout(spacing=8)
        self.box_baixo = StackLayout(spacing=8)
        self.label_final = Label(size_hint=self.proporcao_texto)
        self.box_final = BoxLayout(spacing=8)
        self.refazer_o_texto()

        reiniciar = Button(
            text="Reiniciar"
        )
        reiniciar.bind(on_release=self.reiniciar)

        verificar = Button(
            text="Verificar"
        )
        verificar.bind(on_release=self.verificar)

        

        self.box_final.add_widget(verificar)
        self.box_final.add_widget(reiniciar)

        self.layout.add_widget(Label(text="organize a frase", size_hint=self.proporcao_texto))
        self.layout.add_widget(self.box_cima)
        self.layout.add_widget(Label(text="banco de palavras", size_hint=self.proporcao_texto))
        self.layout.add_widget(self.box_baixo)
        self.layout.add_widget(self.label_final)
        self.layout.add_widget(self.box_final)




    def click_cima(self, indice):
        palavra = self.cima_lista[indice]
        
        self.baixo_lista[self.pos_baixo] = palavra
        self.pos_baixo = self.tamanho_lista

        for x in range(self.tamanho_lista):
            if self.baixo_lista[x] == " ":
                self.pos_baixo = x
                break

        self.cima_lista[indice] = " "
        if indice < self.pos_cima:
            self.pos_cima = indice

        self.refazer_o_texto()

    def click_baixo(self, indice):

        palavra = self.baixo_lista[indice]

        self.cima_lista[self.pos_cima] = palavra
        self.pos_cima = self.tamanho_lista

        for x in range(self.tamanho_lista):
            if self.cima_lista[x] == " ":
                self.pos_cima = x
                break

        self.baixo_lista[indice] = " "
        if indice < self.pos_baixo:
            self.pos_baixo = indice

        self.refazer_o_texto()


    def refazer_o_texto(self):
        self.box_cima.clear_widgets()
        self.box_baixo.clear_widgets()

        for numero in range(len(self.cima_lista)):
            texto_cima = self.cima_lista[numero]
            texto_baixo = self.baixo_lista[numero]

            #parte de cima
            if texto_cima == " ":
                addicinar_cima =  Label(size_hint = (None,None), size = (dp(120),dp(60)))
            else:
                addicinar_cima = Button(text=texto_cima, size_hint = (None,None), size = (dp(120),dp(60)))
                addicinar_cima.bind(on_release=lambda bnt, n=numero:self.click_cima(n))
            self.box_cima.add_widget(addicinar_cima)

            #parte de baixo
            if texto_baixo == " ":
                addicinar_baixo =  Label(size_hint = (None,None), size = (dp(120),dp(60)))
            else:
                addicinar_baixo = Button(text=texto_baixo, size_hint = (None,None), size = (dp(120),dp(60)))
                addicinar_baixo.bind(on_release=lambda bnt, n=numero:self.click_baixo(n))
            self.box_baixo.add_widget(addicinar_baixo)

    def verificar(self, instancia):
        erros = 0
        for numero in range(self.tamanho_lista):
            if self.cima_lista[numero] != self.resposta[numero]:
                erros+=1
        if erros == 0:
            self.label_final.color = (0,1,0,1)
            self.label_final.text="certo"
            abrir_popup(self.manager, self.index, self.questao)
        else:
            self.label_final.color = (1,0,0,1)
            self.label_final.text = "você cometeu " + str(erros) + " erros"

    def reiniciar(self, instancia):
        self.pos_cima = 0
        self.pos_baixo = self.tamanho_lista
        self.cima_lista = [" " for _ in range(self.tamanho_lista)]
        self.baixo_lista = self.resposta.copy()
        random.shuffle(self.baixo_lista)
        self.refazer_o_texto()



class O_Ingles_TentativaApp(App):
    def build(self):
        return Organizar_a_frase(texto="Is this correct")

if __name__ == "__main__":
    O_Ingles_TentativaApp().run()
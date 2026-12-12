from kivy.uix.screenmanager import  Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup

from kivy.uix.label import Label
from kivy.uix.button import Button
from dados.progresso_salvo import carregar_progresso, salvar_progresso
from dados.dados_salvos import sequencia_questão


def abrir_popup(sm, index, questao):

    questao+=1

    conteudo = BoxLayout(
        orientation='vertical',
        padding=15,
        spacing=10
    )

    conteudo.add_widget(
        Label(text='Você acertou!')
    )

    menu = Button(
        text='menu',
    )

    proxima_questao = Button(
        text="proximo"
    )

    def ir_menu(_):
        popup.dismiss()
        sm.current = 'aula'


    def ir_proxima(_):
        popup.dismiss()
        atual = sm.get_screen(sequencia_questão[questao])
        atual.carregar_questao(index,questao)
        sm.current = sequencia_questão[questao]

    conteudo.add_widget(menu)

    

    if questao < 5:
        conteudo.add_widget(proxima_questao)

        proxima_questao.bind(on_press=ir_proxima)

    menu.bind(on_press=ir_menu)
    

    popup = Popup(
        title='Minha Janela',
        content=conteudo,
        size_hint=(0.7, 0.5),
        auto_dismiss=False
    )

    

    return(popup.open())
        
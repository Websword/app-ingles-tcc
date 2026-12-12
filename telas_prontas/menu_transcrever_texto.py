
import threading
import sounddevice as sd
import soundfile as sf
import numpy as np
import wave
import json
import time
import random

from vosk import Model, KaldiRecognizer

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import  Screen

from dados.dados_salvos import dados_questoes

from telas_prontas.popup_proxima_questão import abrir_popup


class Fala_Transcrever(Screen):

    def __init__(self,  **kwargs):
        super().__init__(**kwargs) 

        self.layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        

        self.add_widget(self.layout)




    def carregar_questao(self, index ,questao):

        self.layout.clear_widgets()

        self.lista_np = dados_questoes[index]

        self.index = index
        
        self.questao = questao

        random.shuffle(self.lista_np)

        self.resposta = self.lista_np[0][0]

        self.taxa = 16000
        self.gravando = False
        self.inicio = 0
        self.frames = []
        self.lock = threading.Lock()

        self.status = Label(text="Pronto para gravar")

        self.timer = Label(text="00:00")

        self.btn_gravar = Button(
            text="Iniciar gravação",
            pos_hint={'x': 0, 'y': 0}
        )

        self.btn_parar = Button(
            text="Parar gravação",
            pos_hint={'x': 0, 'y': 0},
            disabled=True
        )

        self.objetivo = Label(
            text = self.resposta
        )

        self.resultado = Label()

        self.box_objetivo = BoxLayout()
        self.box_resultado = BoxLayout()

        self.btn_gravar.bind(
            on_press=self.iniciar_gravacao
        )

        self.btn_parar.bind(
            on_press=self.parar_gravacao
        )

        self.controles_da_gravacao = BoxLayout()
        self.botoes_controle = FloatLayout(size_hint=(1, 1))

        
        self.botoes_controle.add_widget(self.btn_parar)
        self.botoes_controle.add_widget(self.btn_gravar)
        self.controles_da_gravacao.add_widget(self.botoes_controle)
        self.controles_da_gravacao.add_widget(self.timer)

        self.box_objetivo.add_widget(Label(text="objetivo:"))
        self.box_objetivo.add_widget(self.objetivo)
        self.box_resultado.add_widget(Label(text="sua fala:"))
        self.box_resultado.add_widget(self.resultado)

        self.layout.add_widget(self.status)
        self.layout.add_widget(self.controles_da_gravacao)
        self.layout.add_widget(self.box_objetivo)
        self.layout.add_widget(self.box_resultado)



    # THREAD 1: GRAVAÇÃO

    def iniciar_gravacao(self, instance):

        if self.gravando:
            return

        self.frames = []
        self.gravando = True
        self.inicio = time.monotonic()

        self.btn_gravar.disabled = True
        self.btn_gravar.size_hint=(0,0)
        self.btn_gravar.opacity = 0
        self.btn_parar.disabled = False

        self.status.text = "Gravando..."

        self.stream = sd.InputStream(
            samplerate=self.taxa,
            channels=1,
            dtype="int16",
            callback=self.receber_audio
        )

        self.thread_gravacao = threading.Thread(
            target=self.executar_gravacao,
            daemon=True
        )

        self.thread_gravacao.start()

        Clock.schedule_interval(
            self.atualizar_timer, 0.2
        )

    def executar_gravacao(self):

        try:
            self.stream.start()

        except Exception as erro:
            mensagem = str(erro)

            Clock.schedule_once(
                lambda dt: self.erro_gravacao(mensagem)
            )

    def receber_audio(self, indata, frames, time_info, status):

        with self.lock:
            self.frames.append(indata.copy())

    # PARAR GRAVAÇÃO

    def parar_gravacao(self, instance):

        if not self.gravando:
            return

        self.gravando = False

        Clock.unschedule(self.atualizar_timer)

        self.stream.stop()
        self.stream.close()

        self.btn_parar.disabled = True
        self.status.text = "Salvando áudio..."

        with self.lock:
            audio = np.concatenate(self.frames, axis=0)

        threading.Thread(
            target=self.salvar_e_transcrever,
            args=(audio,),
            daemon=True
        ).start()

    def salvar_e_transcrever(self, audio):

        try:
            sf.write(
                "transcrever/audio.wav",
                audio,
                self.taxa,
                subtype="PCM_16"
            )

            Clock.schedule_once(
                lambda dt: self.status_atual("Transcrevendo...")
            )

            texto = self.transcrever()

            Clock.schedule_once(
                lambda dt: self.finalizar(texto)
            )

        except Exception as erro:

            mensagem = str(erro)

            Clock.schedule_once(
                lambda dt: self.erro_gravacao(str(mensagem))
            )

    # THREAD 2: VOSK

    def transcrever(self):

        model = Model("transcrever/vosk-model-small-en-us-0.15")

        audio = wave.open("transcrever/audio.wav", "rb")

        recognizer = KaldiRecognizer(
            model,
            audio.getframerate()
        )

        texto = []

        while True:

            dados = audio.readframes(4000)

            if not dados:
                break

            if recognizer.AcceptWaveform(dados):

                resultado = json.loads(
                    recognizer.Result()
                )

                texto.append(
                    resultado.get("text", "")
                )

        resultado = json.loads(
            recognizer.FinalResult()
        )

        texto.append(
            resultado.get("text", "")
        )

        audio.close()

        return " ".join(texto).strip()

    # ATUALIZAÇÕES DA INTERFACE

    def atualizar_timer(self, dt):

        if not self.gravando:
            return False

        segundos = int(time.monotonic() - self.inicio)

        minutos = segundos // 60
        segundos = segundos % 60

        self.timer.text = f"{minutos:02d}:{segundos:02d}"

    def status_atual(self, texto):
        self.status.text = texto

    def finalizar(self, texto):

        self.resultado.text = texto

        self.status.text = "Transcrição concluída!"

        self.btn_parar.disabled = True
        self.timer.text = "00:00"

        
        if texto == self.resposta:
            self.acertou()

        else:
            self.btn_gravar.size_hint=(1,1)
            self.btn_gravar.opacity = 1
            self.btn_gravar.disabled = False

        

        

    def erro_gravacao(self, erro):

        self.status.text = "Erro: " + erro

        self.btn_gravar.disabled = False
        self.btn_gravar.size_hint=(1,1)
        self.btn_gravar.opacity = 1
        self.btn_parar.disabled = True

        self.gravando = False

    def on_stop(self):

        if self.gravando:
            self.gravando = False

            try:
                self.stream.stop()
                self.stream.close()
            except Exception:
                pass

    def acertou(self):
        self.resultado.color = (0,1,0,1)
        self.objetivo.color = (0,1,0,1)
        abrir_popup(self.manager, self.index, self.questao)

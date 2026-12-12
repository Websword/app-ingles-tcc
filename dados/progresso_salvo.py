import json
import os

ARQUIVO = "dados/progresso.json"

def carregar_progresso():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as arquivo:
            return json.load(arquivo)

    return [
        0,0
    ]


def salvar_progresso(progresso):
    with open(ARQUIVO, "w") as arquivo:
        json.dump(progresso, arquivo, indent=4)
# Aplicativo de ensino de inglês

Protótipo de aplicativo para o ensino de língua inglesa, inspirado em plataformas como o Duolingo. Foi desenvolvido como relatório técnico do Trabalho de Conclusão de Curso (TCC) em Ciência de Dados.

**Autor:** [seu nome]
**Instituição:** [nome da instituição]
**Ano:** 2026

## Funcionalidades

O aplicativo tem cinco janelas:

- menu principal;
- menu de escolha de aula;
- questão de múltipla escolha;
- questão de pronúncia;
- questão de organização de frase.

O conteúdo é composto por duas aulas temáticas, **Frutas** e **Cumprimentos**, cada uma com cinco questões na ordem: múltipla escolha, pronúncia, organização de frase, múltipla escolha e pronúncia.

Na questão de pronúncia, o áudio é gravado pelo microfone e transcrito pelo [Vosk](https://alphacephei.com/vosk/), que funciona offline. A resposta é considerada correta quando a transcrição é idêntica ao texto esperado.

## Tecnologias

- Python 3.12
- [Kivy](https://kivy.org/): interface gráfica
- [Vosk](https://alphacephei.com/vosk/): reconhecimento de fala offline
- [NumPy](https://numpy.org/): tratamento numérico do áudio
- [SoundDevice](https://python-sounddevice.readthedocs.io/): captura de áudio
- [SoundFile](https://python-soundfile.readthedocs.io/): leitura e gravação de arquivos de áudio
- Bibliotecas padrão do Python: `wave`, `json`, `time` e `random`

## Como executar

### 1. Pré-requisitos

- Python 3.12 instalado
- Microfone funcionando no computador

### 2. Baixar o projeto

```bash
git clone https://github.com/[usuario]/[nome-do-repositorio].git
cd [nome-do-repositorio]
```

### 3. Criar o ambiente virtual e instalar as dependências

No Windows:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

No Linux ou macOS:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

No Linux, a biblioteca SoundDevice pode exigir o pacote `libportaudio2` (`sudo apt install libportaudio2`).

### 4. Baixar o modelo de língua inglesa do Vosk

O modelo de reconhecimento de fala **não está incluído** neste repositório por ser um arquivo grande.

1. Acesse https://alphacephei.com/vosk/models.
2. Baixe um modelo de inglês, por exemplo `vosk-model-small-en-us-0.15`.
3. Extraia a pasta do modelo para dentro do projeto, ao lado do arquivo `main_principal.py`.

**[Confirme o nome da pasta do modelo esperado pelo seu código e ajuste aqui.]**

### 5. Executar

```bash
python main_principal.py
```

## Limitações

- Não há sistema de pontuação.
- O progresso do usuário não é salvo: a cada execução as aulas recomeçam.
- O conteúdo (duas aulas de cinco questões) fica armazenado no próprio código.
- A verificação da pronúncia usa comparação exata, o que pode marcar como erro uma fala praticamente correta, já que o reconhecimento de fala pode variar na transcrição.
- O aplicativo foi testado apenas pelo desenvolvedor, em computador.

## Trabalhos futuros

- Pontuação, níveis e salvamento do progresso.
- Verificação da pronúncia por similaridade entre textos (por exemplo, distância de Levenshtein).
- Conteúdo em arquivo externo ou banco de dados.
- Registro de acertos e erros para análise de desempenho e recomendação de exercícios.
- Execução em dispositivos móveis e testes de usabilidade com estudantes.

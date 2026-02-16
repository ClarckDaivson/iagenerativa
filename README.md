# 🧠 Assistente Virtual por Voz com IA Generativa

Projeto completo de **Assistente Virtual por Voz** utilizando **Whisper (Speech-to-Text)**,
**ChatGPT (IA Conversacional)** e **Text-to-Speech**.

## 🚀 Funcionalidades
- 🎙️ Reconhecimento de fala (áudio → texto)
- 🤖 Processamento inteligente com IA generativa
- 🔊 Resposta falada automaticamente
- 🌍 Suporte a múltiplos idiomas (Whisper)

## 🛠️ Tecnologias
- Python 3.8+
- OpenAI API (Whisper + ChatGPT)
- gTTS (Google Text-to-Speech)

## 📂 Estrutura
assistente-virtual-ia/
├── audio/
│   └── pergunta.mp3
├── main.py
├── README.md
└── .gitignore

## 📦 Instalação
```bash
pip install openai gtts
```

## 🔑 Configuração
Linux/macOS:
```bash
export OPENAI_API_KEY="sua_chave_aqui"
```

Windows:
```powershell
setx OPENAI_API_KEY "sua_chave_aqui"
```

## ▶️ Execução
Coloque um áudio chamado `pergunta.mp3` na pasta `audio/` e execute:
```bash
python main.py
```

## 📌 Resultado
- Texto transcrito no terminal
- Resposta em texto
- Arquivo `resposta.mp3` gerado automaticamente

## 📄 Licença
Uso livre para fins educacionais e experimentais.

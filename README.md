🧠 Assistente Virtual por Voz com IA Generativa

Este projeto implementa um Assistente Virtual por Voz utilizando Inteligência Artificial Generativa, integrando Reconhecimento de Fala, IA Conversacional e Síntese de Voz.

A solução permite que o usuário fale com o assistente, tenha sua fala convertida em texto, processada por um modelo de IA e receba a resposta em voz.

🚀 Tecnologias Utilizadas

Python 3.8+

Whisper (Speech-to-Text) — modelo da OpenAI

ChatGPT — IA conversacional

OpenAI API

Google Text-to-Speech (gTTS)

🎯 Objetivo do Projeto

Criar um assistente virtual inteligente capaz de:

🎙️ Receber perguntas por voz

📝 Converter áudio em texto (Speech-to-Text)

🤖 Processar a pergunta usando IA Generativa

🔊 Retornar a resposta em áudio (Text-to-Speech)

Este projeto pode ser utilizado como:

Desafio de Projeto Final

Projeto de Portfólio

Base para Assistentes Virtuais

Estudo prático de IA Generativa

🧩 Arquitetura da Solução

🎤 Usuário grava um áudio

📝 Whisper transcreve o áudio

🤖 ChatGPT processa a pergunta

🔊 gTTS converte a resposta em voz

📂 Estrutura do Projeto
assistente-virtual-ia/
├── audio/
│   └── pergunta.mp3
├── main.py
├── README.md
└── .gitignore

🛠️ Instalação
1️⃣ Clonar o repositório
git clone https://github.com/seu-usuario/assistente-virtual-ia.git
cd assistente-virtual-ia

2️⃣ (Opcional) Criar ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\\Scripts\\activate    # Windows

3️⃣ Instalar dependências
pip install openai gtts

🔑 Configuração da API Key

É necessário configurar sua chave da OpenAI.

Linux / macOS
export OPENAI_API_KEY="sua_chave_aqui"

Windows (PowerShell)
setx OPENAI_API_KEY "sua_chave_aqui"

▶️ Como Executar

Coloque um arquivo de áudio chamado pergunta.mp3 dentro da pasta audio/

Execute o projeto:

python main.py

📌 Resultado Esperado

✅ Texto transcrito exibido no terminal

✅ Resposta gerada pelo ChatGPT

✅ Arquivo resposta.mp3 com a resposta falada

📁 Arquivo .gitignore
.env
__pycache__/
*.pyc
audio/*.mp3

🌟 Possíveis Evoluções

🎙️ Conversação em tempo real via microfone

🌍 Tradução automática de idiomas

🌐 API REST com FastAPI

🖥 Interface Web com Streamlit

🧠 Memória de conversas

🔊 Voz neural avançada

📄 Licença

Este projeto é livre para fins educacionais, acadêmicos e experimentais.

👨‍💻 Autor

Projeto desenvolvido como Desafio de Projeto Final para estudo e aplicação prática de IA Generativa.

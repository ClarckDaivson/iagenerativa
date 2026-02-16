import os
import openai
from gtts import gTTS

openai.api_key = os.getenv("OPENAI_API_KEY")

def transcrever_audio(caminho_audio):
    with open(caminho_audio, "rb") as audio:
        resposta = openai.audio.transcriptions.create(
            file=audio,
            model="whisper-1"
        )
    return resposta["text"]

def perguntar_chatgpt(pergunta):
    resposta = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um assistente virtual útil e educado."},
            {"role": "user", "content": pergunta}
        ]
    )
    return resposta.choices[0].message.content

def falar_texto(texto, arquivo_saida="resposta.mp3"):
    tts = gTTS(text=texto, lang="pt")
    tts.save(arquivo_saida)
    print(f"🔊 Áudio gerado: {arquivo_saida}")

if __name__ == "__main__":
    audio_entrada = "audio/pergunta.mp3"
    print("🎙️ Transcrevendo áudio...")
    texto = transcrever_audio(audio_entrada)
    print("📝 Texto reconhecido:", texto)

    print("🤖 Consultando ChatGPT...")
    resposta = perguntar_chatgpt(texto)
    print("💬 Resposta:", resposta)

    falar_texto(resposta)

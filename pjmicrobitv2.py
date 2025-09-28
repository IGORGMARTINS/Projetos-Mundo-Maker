import pygame
import os
import serial  # type: ignore
import time
import threading

# Configuração da porta do micro:bit
PORTA_MICROBIT = "COM3"  # No Windows (verifique no Gerenciador de Dispositivos)
# PORTA_MICROBIT = "/dev/ttyACM0"  # No Linux/Mac

# Iniciar a comunicação com o micro:bit
ser = serial.Serial(PORTA_MICROBIT, baudrate=115200, timeout=1)

# Configuração da pasta de áudios
PASTA_AUDIO = "C:\\proj3A\\AUDIO"  # Atenção à barra invertida dupla

# Iniciar pygame para tocar áudio
pygame.mixer.init()

# Controle do áudio
audio_tocando = False
indice_atual = 0  # Índice do áudio a ser tocado

# Lista de arquivos ordenada (alfabeticamente)
arquivos = sorted([
    f for f in os.listdir(PASTA_AUDIO)
    if f.endswith((".mp3", ".wav", ".mpeg"))
])

def tocar_audio_sequencial():
    global audio_tocando, indice_atual

    if not arquivos:
        print("Nenhum arquivo de áudio encontrado.")
        return

    if indice_atual >= len(arquivos):
        indice_atual = 0  # Reinicia do começo após o último áudio

    arquivo = arquivos[indice_atual]
    caminho_audio = os.path.join(PASTA_AUDIO, arquivo)
    print(f"Tocando: {arquivo}")

    pygame.mixer.music.load(caminho_audio)
    pygame.mixer.music.play()
    audio_tocando = True
    indice_atual += 1  # Próximo arquivo da sequência

    tempo_inicial = time.time()
    while audio_tocando and time.time() - tempo_inicial < 10:  # 10 segundos
        time.sleep(0.6)

    pygame.mixer.music.stop()
    audio_tocando = False
    print("Áudio parado.")

def monitorar_teclado():
    """Thread para capturar a tecla 'P' e parar o áudio."""
    global audio_tocando
    while True:
        comando = input().strip().upper()
        if comando == "P" and audio_tocando:
            print("Parando áudio...")
            pygame.mixer.music.stop()
            audio_tocando = False

# Iniciar thread para monitorar a tecla 'P'
threading.Thread(target=monitorar_teclado, daemon=True).start()

# Loop principal: escuta comando do micro:bit
while True:
    if ser.in_waiting:
        comando = ser.readline().decode().strip()
        if comando == "TOCAR":
            tocar_audio_sequencial()

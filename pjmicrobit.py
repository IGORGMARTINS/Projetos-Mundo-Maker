import pygame
import os
import random
import serial

# Configuração da porta do micro:bit (verifique no seu sistema)
PORTA_MICROBIT = "COM3"  # No Windows (verifique no Gerenciador de Dispositivos)
# PORTA_MICROBIT = "/dev/ttyACM0"  # No Linux/Mac

# Iniciar a comunicação com o micro:bit
ser = serial.Serial(PORTA_MICROBIT, baudrate=115200, timeout=1)

# Configuração da pasta de áudios
PASTA_AUDIO = "C:\proj3A\AUDIO"

# Iniciar pygame para tocar áudio
pygame.mixer.init()

def tocar_audio():
    arquivos = [f for f in os.listdir(PASTA_AUDIO) if f.endswith((".mp3", ".wav", ".mpeg"))]
    if arquivos:
        arquivo = random.choice(arquivos)
        caminho_audio = os.path.join(PASTA_AUDIO, arquivo)
        print(f"Tocando: {arquivo}")
        pygame.mixer.music.load(caminho_audio)
        pygame.mixer.music.play()
    else:
        print("Nenhum arquivo de áudio encontrado.")

while True:
    if ser.in_waiting:
        comando = ser.readline().decode().strip()
        if comando == "TOCAR":
            tocar_audio()

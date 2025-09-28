import pygame
import os
import serial
import time
import threading
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

# Configuração da porta do micro:bit
PORTA_MICROBIT = "COM3"  # Altere conforme necessário

# Iniciar a comunicação com o micro:bit
ser = serial.Serial(PORTA_MICROBIT, baudrate=115200, timeout=1)

# Caminho da pasta com os áudios
PASTA_AUDIO = "C:\\proj3A\\AUDIO"

# Caminho da logo da escola
CAMINHO_LOGO = "C:\\proj3A\\logo\\logo.PNG"  # Substitua por sua imagem

# Inicializa o pygame mixer
pygame.mixer.init()

# Lista de áudios ordenada
arquivos = sorted([
    f for f in os.listdir(PASTA_AUDIO)
    if f.endswith((".mp3", ".wav", ".mpeg"))
])

# Controle do índice e estado do áudio
indice_atual = 0
audio_tocando = False

# ---------- Funções ----------
def tocar_audio_sequencial():
    global indice_atual, audio_tocando

    if not arquivos:
        audio_label.config(text="Nenhum áudio encontrado.")
        return

    if indice_atual >= len(arquivos):
        indice_atual = 0

    arquivo = arquivos[indice_atual]
    caminho_audio = os.path.join(PASTA_AUDIO, arquivo)
    audio_label.config(text=f"Tocando agora: {arquivo}")
    pygame.mixer.music.load(caminho_audio)
    pygame.mixer.music.play()
    audio_tocando = True
    indice_atual += 1

    tempo_inicial = time.time()
    while audio_tocando and time.time() - tempo_inicial < 10:
        time.sleep(0.5)

    pygame.mixer.music.stop()
    audio_tocando = False
    audio_label.config(text="Áudio parado.")

def parar_audio():
    global audio_tocando
    if audio_tocando:
        pygame.mixer.music.stop()
        audio_tocando = False
        audio_label.config(text="Áudio parado.")

def escutar_microbit():
    """Thread que escuta comandos do micro:bit."""
    while True:
        if ser.in_waiting:
            comando = ser.readline().decode().strip()
            if comando == "TOCAR" and not audio_tocando:
                tocar_audio_sequencial()

# ---------- Interface gráfica ----------
janela = tk.Tk()
janela.title("Reprodutor de Áudio Escolar")
janela.geometry("400x300")
janela.resizable(False, False)

# Carregar e exibir a logo
try:
    imagem_original = Image.open(CAMINHO_LOGO)
    imagem_redimensionada = imagem_original.resize((120, 120))
    imagem_tk = ImageTk.PhotoImage(imagem_redimensionada)
    logo_label = tk.Label(janela, image=imagem_tk)
    logo_label.pack(pady=5)
except Exception as e:
    print(f"Erro ao carregar a logo: {e}")

# Nome fixo da escola (pode ser alterado)
escola_label = ttk.Label(janela, text="SESC Cachoeiro de Itapemirim", font=("Arial", 14))
escola_label.pack(pady=5)

# Nome do áudio atual
audio_label = ttk.Label(janela, text="Nenhum áudio tocando.", font=("Arial", 12))
audio_label.pack(pady=10)

# Botão de parar
parar_btn = ttk.Button(janela, text="Parar Áudio", command=parar_audio)
parar_btn.pack(pady=10)

# ---------- Threads ----------
threading.Thread(target=escutar_microbit, daemon=True).start()

# Iniciar interface
janela.mainloop()

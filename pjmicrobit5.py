import pygame
import os
import serial
import time
import threading
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import random
import serial.tools.list_ports

# ---------- Função para detectar porta do micro:bit ----------
def encontrar_microbit():
    portas = list(serial.tools.list_ports.comports())
    for porta in portas:
        if "Micro" in porta.description or "mbed" in porta.description or "Serial" in porta.description:
            return porta.device
    raise Exception("Micro:bit não encontrado. Verifique a conexão.")

# Tenta encontrar o micro:bit automaticamente
try:
    PORTA_MICROBIT = encontrar_microbit()
    ser = serial.Serial(PORTA_MICROBIT, baudrate=115200, timeout=1)
    print(f"Micro:bit conectado em {PORTA_MICROBIT}")
except Exception as e:
    print(e)
    exit()

# Caminho da pasta com os áudios
PASTA_AUDIO = "C:\\proj3A\\AUDIO"

# Caminho da logo da escola
CAMINHO_LOGO = "C:\\proj3A\\logo\\logo.PNG"

# Inicializa o pygame mixer
pygame.mixer.init()

# Lista de áudios disponíveis
arquivos = [
    f for f in os.listdir(PASTA_AUDIO)
    if f.endswith((".mp3", ".wav", ".mpeg"))
]

# Variáveis de controle
audio_tocando = False
ultimo_arquivo = None  # <--- NOVO: guarda o último áudio tocado

# ---------- Funções ----------
def tocar_audio_aleatorio():
    global audio_tocando, ultimo_arquivo

    if not arquivos:
        audio_label.config(text="Nenhum áudio encontrado.")
        return

    # Garante que o próximo áudio não seja o mesmo que o último
    opcoes = arquivos.copy()
    if ultimo_arquivo in opcoes and len(opcoes) > 1:
        opcoes.remove(ultimo_arquivo)

    arquivo = random.choice(opcoes)
    caminho_audio = os.path.join(PASTA_AUDIO, arquivo)
    audio_label.config(text=f"Tocando agora: {arquivo}")
    pygame.mixer.music.load(caminho_audio)
    pygame.mixer.music.play()
    audio_tocando = True
    ultimo_arquivo = arquivo  # Atualiza o último arquivo tocado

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
                tocar_audio_aleatorio()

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

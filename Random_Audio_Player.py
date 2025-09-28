import os
import random
import pygame
import time
import threading
import subprocess

def install_requirements():
    try:
        subprocess.run(["pip", "install", "-r", "requirements.txt"], check=True)
        print("Todas as dependências foram verificadas e instaladas.")
    except subprocess.CalledProcessError:
        print("Erro ao instalar as dependências.")

def play_random_audio(directory):
    try:
        files = [f for f in os.listdir(directory) if f.endswith(('.mp3', '.wav', '.ogg', '.mpeg'))]
        if not files:
            print("Nenhum arquivo de áudio encontrado na pasta.")
            return
        
        random_file = random.choice(files)
        file_path = os.path.join(directory, random_file)
        
        print(f"Tocando: {random_file} por 20 segundos (Pressione 'P' para parar)")
        
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        
        def stop_audio():
            while True:
                user_input = input().strip().lower()
                if user_input == 'p':
                    pygame.mixer.music.stop()
                    print("Áudio parado.")
                    break
        
        stop_thread = threading.Thread(target=stop_audio, daemon=True)
        stop_thread.start()
        
        time.sleep(20)
        pygame.mixer.music.stop()
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    install_requirements()
    audio_folder = "C:\proj3A\AUDIO"  # Substitua pelo caminho correto
    play_random_audio(audio_folder)

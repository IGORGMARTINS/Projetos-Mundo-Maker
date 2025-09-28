import os
import random
import pygame

def play_random_audio(directory):
    # Lista todos os arquivos na pasta especificada
    try:
        files = [f for f in os.listdir(directory) if f.endswith(('.mp3', '.wav', '.ogg', '.mpeg'))]
        if not files:
            print("Nenhum arquivo de áudio encontrado na pasta.")
            return
        
        # Escolhe um arquivo aleatório
        random_file = random.choice(files)
        file_path = os.path.join(directory, random_file)
        
        print(f"Tocando: {random_file}")
        
        # Inicializa o pygame e reproduz o áudio
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        
        # Aguarda a finalização da música
        while pygame.mixer.music.get_busy():
            continue
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    audio_folder = "C:\proj3A\AUDIO"  # Substitua pelo caminho correto
    play_random_audio(audio_folder)

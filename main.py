#!/usr/bin/env python3
"""
GemidaBot - Ferramenta de trollagem que adiciona gemidão em vídeos
"""

import subprocess
import sys
import os
import argparse


def verificar_ffmpeg():
    """Verifica se o FFmpeg está instalado"""
    try:
        subprocess.run(["ffmpeg", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except FileNotFoundError:
        return False


def adicionar_audio_video(video_entrada, audio_entrada, video_saida, delay=5000):
    """
    Adiciona áudio ao vídeo com delay configurável
    
    Args:
        video_entrada: Caminho do vídeo original
        audio_entrada: Caminho do áudio a ser adicionado (ex: gemidão)
        video_saida: Caminho do vídeo final
        delay: Delay em milissegundos para o áudio (padrão: 5000ms = 5s)
    """
    
    # Verificar se os arquivos existem
    if not os.path.exists(video_entrada):
        print(f"❌ Erro: Vídeo '{video_entrada}' não encontrado!")
        return False
    
    if not os.path.exists(audio_entrada):
        print(f"❌ Erro: Áudio '{audio_entrada}' não encontrado!")
        return False
    
    print(f"🎬 Processando vídeo: {video_entrada}")
    print(f"🔊 Adicionando áudio: {audio_entrada}")
    print(f"⏱️  Delay: {delay}ms ({delay/1000}s)")
    
    cmd = [
        "ffmpeg",
        "-i", video_entrada,
        "-i", audio_entrada,
        "-filter_complex",
        f"[1:a]adelay={delay}|{delay}[a1];"
        "[0:a][a1]amix=inputs=2:duration=first:dropout_transition=0[aout]",
        
        "-map", "0:v",       # vídeo original
        "-map", "[aout]",    # áudio final mixado
        
        # Reencoding necessário para WhatsApp mostrar thumbnail
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "23",
        
        "-c:a", "aac",
        "-b:a", "192k",
        
        # Exigido para thumbnail no WhatsApp
        "-movflags", "+faststart",
        
        "-y",  # Sobrescrever sem perguntar
        video_saida
    ]
    
    try:
        resultado = subprocess.run(cmd, check=True)
        print(f"\n✅ Vídeo criado com sucesso: {video_saida}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erro ao processar vídeo: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="🎵 GemidaBot - Adiciona gemidão (ou qualquer áudio) em vídeos para trollagens",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  %(prog)s video.mp4                          # Usa audio.mp3 como padrão
  %(prog)s video.mp4 -a gemidao.mp3           # Especifica o áudio
  %(prog)s video.mp4 -o trollado.mp4          # Define nome de saída
  %(prog)s video.mp4 -d 3000                  # Delay de 3 segundos
  %(prog)s video.mp4 -a som.mp3 -o final.mp4 -d 7000
        """
    )
    
    parser.add_argument("video", help="Vídeo de entrada (ex: video.mp4)")
    parser.add_argument("-a", "--audio", default="audio.mp3", 
                        help="Áudio para adicionar (padrão: audio.mp3)")
    parser.add_argument("-o", "--output", default="video_final_whatsapp.mp4",
                        help="Vídeo de saída (padrão: video_final_whatsapp.mp4)")
    parser.add_argument("-d", "--delay", type=int, default=5000,
                        help="Delay do áudio em milissegundos (padrão: 5000)")
    
    args = parser.parse_args()
    
    # Verificar FFmpeg
    if not verificar_ffmpeg():
        print("❌ FFmpeg não encontrado! Instale com:")
        print("   Ubuntu/Debian: sudo apt install ffmpeg")
        print("   Fedora: sudo dnf install ffmpeg")
        print("   Arch: sudo pacman -S ffmpeg")
        sys.exit(1)
    
    # Processar vídeo
    sucesso = adicionar_audio_video(
        args.video,
        args.audio,
        args.output,
        args.delay
    )
    
    sys.exit(0 if sucesso else 1)


if __name__ == "__main__":
    main()

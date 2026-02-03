import subprocess

video = "video.mp4"
audio = "audio.mp3"
saida = "video_final_whatsapp.mp4"

cmd = [
    "ffmpeg",
    "-i", video,
    "-i", audio,
    "-filter_complex",
    "[1:a]adelay=5000|5000[a1];"
    "[0:a][a1]amix=inputs=2:duration=first:dropout_transition=0[aout]",
    
    "-map", "0:v",       # vídeo original
    "-map", "[aout]",    # áudio final mixado

    # 🔥 REENCODING NECESSÁRIO PARA WHATSAPP MOSTRAR THUMB
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", "23",

    "-c:a", "aac",
    "-b:a", "192k",

    # 🔥 EXIGIDO PARA THUMB
    "-movflags", "+faststart",

    saida
]

subprocess.run(cmd)

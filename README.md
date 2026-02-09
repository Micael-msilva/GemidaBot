# 🎵 GemidaBot

Ferramenta de trollagem que adiciona gemidão (ou qualquer áudio) em vídeos. Perfeito para criar vídeos de suspeitos! 😈

## 📋 Descrição

O GemidaBot usa FFmpeg para mixar um áudio (como o famoso gemidão do WhatsApp) em um vídeo, com delay configurável. O vídeo resultante é otimizado para WhatsApp, garantindo que a thumbnail seja exibida corretamente.

## ✨ Funcionalidades

- ✅ Adiciona áudio em qualquer vídeo
- ⏱️ Delay configurável (padrão: 5 segundos)
- 📱 Otimizado para WhatsApp (thumbnail funcionando)
- 🎬 Mantém qualidade do vídeo original
- 🔊 Mixagem de áudio automática (não substitui, adiciona sobre o áudio original)
- 💻 Interface de linha de comando simples

## 🚀 Instalação

### 1. Instalar FFmpeg

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Fedora:**
```bash
sudo dnf install ffmpeg
```

**Arch Linux:**
```bash
sudo pacman -S ffmpeg
```

### 2. Instalar Python 3

O Python 3 geralmente já vem instalado no Linux. Verifique com:
```bash
python3 --version
```

### 3. Clonar ou baixar este repositório

```bash
git clone https://github.com/seu-usuario/GemidaBot.git
cd GemidaBot
```

Ou baixe manualmente e extraia os arquivos.

## 📖 Como usar

### Uso básico

1. Coloque seu vídeo e o arquivo de áudio (gemidão) na pasta do GemidaBot
2. Renomeie o áudio para `audio.mp3` (ou use a opção `-a`)
3. Execute:

```bash
python3 main.py seu_video.mp4
```

O vídeo final será salvo como `video_final_whatsapp.mp4`

### Opções avançadas

```bash
# Especificar arquivo de áudio personalizado
python3 main.py video.mp4 -a gemidao.mp3

# Definir nome do arquivo de saída
python3 main.py video.mp4 -o video_trollado.mp4

# Ajustar delay (em milissegundos)
python3 main.py video.mp4 -d 3000  # 3 segundos

# Combinar todas as opções
python3 main.py video.mp4 -a gemidao.mp3 -o final.mp4 -d 7000
```

### Ver ajuda

```bash
python3 main.py --help
```

## 🎯 Exemplos práticos

### Exemplo 1: Trollagem básica
```bash
python3 main.py video_amigo.mp4
```
Adiciona o gemidão após 5 segundos do vídeo.

### Exemplo 2: Trollagem com delay personalizado
```bash
python3 main.py video.mp4 -d 10000
```
Gemidão aparece após 10 segundos (delay de 10000ms).

### Exemplo 3: Usar outro áudio de trollagem
```bash
python3 main.py video.mp4 -a risada.mp3 -d 2000
```
Adiciona uma risada após 2 segundos.

## 📁 Estrutura de arquivos

```
GemidaBot/
├── main.py              # Script principal
├── README.md            # Este arquivo
├── audio.mp3            # Seu arquivo de áudio (gemidão)
└── video.mp4            # Seu vídeo (exemplo)
```

## ⚙️ Parâmetros

| Parâmetro | Curto | Descrição | Padrão |
|-----------|-------|-----------|--------|
| `video` | - | Vídeo de entrada (obrigatório) | - |
| `--audio` | `-a` | Arquivo de áudio para adicionar | `audio.mp3` |
| `--output` | `-o` | Nome do vídeo de saída | `video_final_whatsapp.mp4` |
| `--delay` | `-d` | Delay do áudio (em milissegundos) | `5000` (5s) |

## 🎥 Formatos suportados

- **Vídeo:** MP4, AVI, MOV, MKV, WebM, e outros suportados pelo FFmpeg
- **Áudio:** MP3, WAV, AAC, M4A, OGG, e outros suportados pelo FFmpeg

## 🔧 Como funciona

1. O script lê o vídeo e o áudio
2. Adiciona um delay configurável ao áudio
3. Mixa o áudio original do vídeo com o novo áudio
4. Recodifica o vídeo usando H.264 (libx264)
5. Converte o áudio para AAC a 192kbps
6. Adiciona a flag `faststart` para otimizar para streaming/WhatsApp
7. Salva o resultado final

## ⚠️ Observações

- O processo de recodificação pode demorar dependendo do tamanho do vídeo
- O arquivo final terá tamanho diferente do original devido à recodificação
- O áudio é **mixado**, não substituído (o áudio original permanece)
- Para vídeos grandes, considere usar um preset mais rápido (altere `medium` para `fast` no código)

## 🐛 Problemas comuns

### FFmpeg não encontrado
```
❌ FFmpeg não encontrado!
```
**Solução:** Instale o FFmpeg conforme as instruções de instalação acima.

### Arquivo não encontrado
```
❌ Erro: Vídeo 'video.mp4' não encontrado!
```
**Solução:** Verifique se o arquivo existe no diretório atual ou forneça o caminho completo.

### Erro de permissão
```
Permission denied
```
**Solução:** Torne o script executável:
```bash
chmod +x main.py
./main.py video.mp4
```

## 🤝 Contribuindo

Sinta-se à vontade para abrir issues ou enviar pull requests com melhorias!

## 📜 Licença

Este projeto é livre para uso pessoal e educacional. Use com responsabilidade! 😄

## ⚠️ Aviso Legal

Esta ferramenta é destinada apenas para fins de entretenimento e trollagem amigável. Use com responsabilidade e apenas com pessoas que apreciam esse tipo de humor. Não nos responsabilizamos pelo uso inadequado da ferramenta.

---

**Divirta-se trollando! 🎭**

Made with 💚 for trollagens épicas

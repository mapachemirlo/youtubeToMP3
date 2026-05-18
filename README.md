# youtubeToMP3

Script en Python para descargar el audio de un video de YouTube y guardarlo como MP3.

## Requisitos

- Python 3.8 o superior
- [ffmpeg](https://ffmpeg.org/) instalado y accesible en el `PATH` (necesario para extraer el audio a MP3)

En macOS puedes instalar ffmpeg con Homebrew:

```bash
brew install ffmpeg
```

## Instalación

1. Clona o entra al directorio del proyecto:

   ```bash
   cd youtubeToMP3
   ```

2. Crea un entorno virtual e instala las dependencias:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

Para salir del entorno virtual usa `deactivate`. En sesiones futuras solo necesitas activarlo de nuevo con `source venv/bin/activate`.

## Uso

Con el entorno virtual activo:

```bash
python3 youtube_to_mp3.py 'URL_DEL_VIDEO'
```

> Envuelve siempre la URL en comillas simples para evitar que el shell interprete los caracteres `?`, `=` y `&`.

### Opciones

| Opción          | Descripción                                                     | Por defecto |
|-----------------|-----------------------------------------------------------------|-------------|
| `-o`, `--output`| Directorio donde se guardan los MP3                             | `./downloads` |
| `-q`, `--quality`| Bitrate del MP3 en kbps                                        | `192` |
| `--playlist`    | Descarga la playlist completa si la URL incluye `&list=...`      | desactivado (solo el video) |

### Ejemplos

Descargar un único video:

```bash
python3 youtube_to_mp3.py 'https://www.youtube.com/watch?v=QjH5xELZD-Q'
```

Descargar a un directorio concreto y con bitrate 320 kbps:

```bash
python3 youtube_to_mp3.py -o ~/Music -q 320 'https://www.youtube.com/watch?v=QjH5xELZD-Q'
```

Descargar una playlist entera:

```bash
python3 youtube_to_mp3.py --playlist 'https://www.youtube.com/playlist?list=PLxxxxxx'
```

## Notas

- Si la URL trae `&list=RD...` (Mix/Radio de YouTube), por defecto solo se descarga el video. Usa `--playlist` para forzar la descarga completa.
- Los archivos se guardan en `./downloads` salvo que indiques otro directorio con `-o`.

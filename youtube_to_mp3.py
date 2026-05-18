#!/usr/bin/env python3
"""Descarga el audio de un video de YouTube y lo guarda como MP3."""

import argparse
import sys
from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


def download_as_mp3(
    url: str, output_dir: Path, quality: str = "192", playlist: bool = False
) -> Path:
    url = url.replace("\\", "")
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "noplaylist": not playlist,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            }
        ],
        "quiet": False,
        "no_warnings": False,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        base = Path(ydl.prepare_filename(info))
        return base.with_suffix(".mp3")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convierte un video de YouTube en MP3."
    )
    parser.add_argument("url", help="URL del video de YouTube a descargar")
    parser.add_argument(
        "-o",
        "--output",
        default="downloads",
        help="Directorio de salida (por defecto: ./downloads)",
    )
    parser.add_argument(
        "-q",
        "--quality",
        default="192",
        help="Bitrate del MP3 en kbps (por defecto: 192)",
    )
    parser.add_argument(
        "--playlist",
        action="store_true",
        help="Descargar la playlist completa si la URL la incluye (por defecto: solo el video)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output).expanduser().resolve()

    try:
        mp3_path = download_as_mp3(args.url, output_dir, args.quality, args.playlist)
    except DownloadError as exc:
        print(f"Error al descargar: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nDescarga cancelada por el usuario.", file=sys.stderr)
        return 130

    print(f"\nMP3 guardado en: {mp3_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

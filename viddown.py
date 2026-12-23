import os
import shutil
import sys
from pathlib import Path

import yt_dlp


CARPETA_DESCARGAS = Path.home() / "Downloads"

FORMATO_1080P = (
    "bv*[height<=1080][ext=mp4]+ba[ext=m4a]"
    "/bv*[height<=1080]+ba"
    "/b[height<=1080]"
)


class Color:
    ROJO = "\033[1;31m"
    VERDE = "\033[1;32m"
    AMARILLO = "\033[1;33m"
    AZUL = "\033[1;34m"
    BLANCO = "\033[1;37m"
    GRIS = "\033[1;30m"
    FIN = "\033[0m"


BANNER = rf"""{Color.ROJO}
██╗   ██╗██╗██████╗ ██████╗  ██████╗ ██╗    ██╗███╗   ██╗
██║   ██║██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║████╗  ██║
██║   ██║██║██║  ██║██║  ██║██║   ██║██║ █╗ ██║██╔██╗ ██║
╚██╗ ██╔╝██║██║  ██║██║  ██║██║   ██║██║███╗██║██║╚██╗██║
 ╚████╔╝ ██║██████╔╝██████╔╝╚██████╔╝╚███╔███╔╝██║ ╚████║
  ╚═══╝  ╚═╝╚═════╝ ╚═════╝  ╚═════╝  ╚══╝╚══╝ ╚═╝  ╚═══╝

        [ V I D D O W N - Downloader ]
                Created by Nahim
{Color.FIN}
{Color.GRIS}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Color.FIN}
{Color.ROJO} Los videos se guardan en:{Color.FIN} {Color.BLANCO}{CARPETA_DESCARGAS}{Color.FIN}
{Color.GRIS}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Color.FIN}
"""


def carpeta_del_programa():
    # Cuando corre como .exe, sys.executable apunta al ejecutable
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent


def buscar_ffmpeg():
    """Busca ffmpeg en este orden: junto al programa, en el PATH y en imageio-ffmpeg."""
    local = carpeta_del_programa() / "ffmpeg" / "bin"
    if (local / "ffmpeg.exe").exists() or (local / "ffmpeg").exists():
        return str(local)

    en_sistema = shutil.which("ffmpeg")
    if en_sistema:
        return en_sistema

    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except (ImportError, RuntimeError):
        return None


def mostrar_progreso(estado):
    if estado["status"] == "downloading":
        porcentaje = estado.get("_percent_str", "").strip()
        velocidad = estado.get("_speed_str", "").strip()
        print(f"\r{Color.AZUL}   Descargando... {porcentaje} a {velocidad}{Color.FIN}   ",
              end="", flush=True)
    elif estado["status"] == "finished":
        print(f"\n{Color.AMARILLO}   Uniendo video y audio...{Color.FIN}")


def descargar(url, ffmpeg):
    opciones = {
        "format": FORMATO_1080P,
        "merge_output_format": "mp4",
        "outtmpl": str(CARPETA_DESCARGAS / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "ffmpeg_location": ffmpeg,
        "progress_hooks": [mostrar_progreso],
        "quiet": True,
        "no_warnings": True,
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(url, download=True)
        return info.get("title", "video")


def pedir_enlace():
    print(f"{Color.BLANCO}Pega el enlace del video (o deja vacío para salir):{Color.FIN}")
    return input(f"{Color.ROJO}> {Color.FIN}").strip()


def main():
    # Activa los colores ANSI en la consola de Windows
    if os.name == "nt":
        os.system("")

    os.system("cls" if os.name == "nt" else "clear")
    print(BANNER)

    ffmpeg = buscar_ffmpeg()
    if ffmpeg is None:
        print(f"{Color.ROJO}[!] No se encontró ffmpeg.{Color.FIN}")
        print("    Instálalo con: pip install imageio-ffmpeg")
        input("\nPresiona ENTER para salir...")
        return

    CARPETA_DESCARGAS.mkdir(parents=True, exist_ok=True)

    while True:
        url = pedir_enlace()
        if not url:
            break

        print(f"\n{Color.AMARILLO}[⌛] Buscando el video en 1080p...{Color.FIN}")
        try:
            titulo = descargar(url, ffmpeg)
            print(f"{Color.VERDE}[✔] Listo: {titulo}{Color.FIN}\n")
        except yt_dlp.utils.DownloadError as error:
            print(f"\n{Color.ROJO}[!] No se pudo descargar: {error}{Color.FIN}\n")
        except KeyboardInterrupt:
            print(f"\n{Color.ROJO}[!] Descarga cancelada{Color.FIN}\n")

    print(f"{Color.GRIS}Hasta luego. Tus videos están en {CARPETA_DESCARGAS}{Color.FIN}")


if __name__ == "__main__":
    main()

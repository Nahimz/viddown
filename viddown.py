import os
import shutil
import sys
from pathlib import Path

import yt_dlp


CARPETA_DESCARGAS = Path.home() / "Downloads"

CALIDADES_VIDEO = [2160, 1440, 1080, 720, 480, 360]
CALIDAD_POR_DEFECTO = 1080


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
{Color.ROJO} Los archivos se guardan en:{Color.FIN} {Color.BLANCO}{CARPETA_DESCARGAS}{Color.FIN}
{Color.GRIS}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Color.FIN}
"""


def carpeta_del_programa():
    # Cuando corre como .exe, sys.executable apunta al ejecutable
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent


def carpeta_interna():
    # Dentro del .exe, los archivos incluidos se extraen en sys._MEIPASS
    return Path(getattr(sys, "_MEIPASS", carpeta_del_programa()))


def buscar_deno():
    """YouTube pide resolver un reto en JavaScript y yt-dlp usa Deno para eso."""
    incluido = carpeta_interna() / "deno.exe"
    if incluido.exists():
        return str(incluido)

    en_sistema = shutil.which("deno")
    if en_sistema:
        return en_sistema

    try:
        import deno
        return deno.find_deno_bin()
    except (ImportError, OSError, RuntimeError):
        return None


def preparar_deno():
    # yt-dlp busca Deno en el PATH, así que basta con agregar su carpeta
    ruta = buscar_deno()
    if ruta:
        carpeta = str(Path(ruta).parent)
        os.environ["PATH"] = carpeta + os.pathsep + os.environ.get("PATH", "")
    return ruta is not None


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
        print(f"\n{Color.AMARILLO}   Procesando archivo...{Color.FIN}")


def opciones_video(altura):
    return {
        "format": (
            f"bv*[height<={altura}][ext=mp4]+ba[ext=m4a]"
            f"/bv*[height<={altura}]+ba"
            f"/b[height<={altura}]"
        ),
        "merge_output_format": "mp4",
    }


def opciones_audio():
    return {
        "format": "ba/b",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }


def descargar(url, ffmpeg, opciones_formato):
    opciones = {
        "outtmpl": str(CARPETA_DESCARGAS / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "ffmpeg_location": ffmpeg,
        "progress_hooks": [mostrar_progreso],
        # YouTube corta las peticiones grandes; en bloques de 10 MB no lo hace
        "http_chunk_size": 10 * 1024 * 1024,
        "retries": 10,
        "fragment_retries": 10,
        "quiet": True,
        "no_warnings": True,
        **opciones_formato,
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(url, download=True)
        return info.get("title", "archivo")


def elegir(pregunta, opciones, por_defecto):
    """Muestra un menú numerado y devuelve la opción elegida."""
    print(f"\n{Color.BLANCO}{pregunta}{Color.FIN}")
    for numero, (texto, _) in enumerate(opciones, start=1):
        marca = f" {Color.GRIS}(por defecto){Color.FIN}" if numero == por_defecto else ""
        print(f"  {Color.ROJO}{numero}{Color.FIN}) {texto}{marca}")

    while True:
        respuesta = input(f"{Color.ROJO}> {Color.FIN}").strip()
        if not respuesta:
            return opciones[por_defecto - 1][1]
        if respuesta.isdigit() and 1 <= int(respuesta) <= len(opciones):
            return opciones[int(respuesta) - 1][1]
        print(f"{Color.ROJO}   Escribe un número del 1 al {len(opciones)}{Color.FIN}")


def pedir_formato():
    tipo = elegir("¿Qué quieres descargar?", [
        ("Video (MP4)", "video"),
        ("Solo audio (MP3)", "audio"),
    ], por_defecto=1)

    if tipo == "audio":
        return opciones_audio(), "audio en MP3"

    calidades = [(f"{altura}p", altura) for altura in CALIDADES_VIDEO]
    altura = elegir("¿En qué calidad?", calidades,
                    por_defecto=CALIDADES_VIDEO.index(CALIDAD_POR_DEFECTO) + 1)
    return opciones_video(altura), f"video en {altura}p"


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

    if not preparar_deno():
        print(f"{Color.AMARILLO}[!] No se encontró Deno. Algunos videos pueden fallar.{Color.FIN}")
        print("    Instálalo con: pip install deno\n")

    CARPETA_DESCARGAS.mkdir(parents=True, exist_ok=True)

    while True:
        url = pedir_enlace()
        if not url:
            break

        try:
            opciones_formato, descripcion = pedir_formato()
            print(f"\n{Color.AMARILLO}[⌛] Descargando {descripcion}...{Color.FIN}")
            titulo = descargar(url, ffmpeg, opciones_formato)
            print(f"{Color.VERDE}[✔] Listo: {titulo}{Color.FIN}\n")
        except yt_dlp.utils.DownloadError as error:
            print(f"\n{Color.ROJO}[!] No se pudo descargar: {error}{Color.FIN}\n")
        except KeyboardInterrupt:
            print(f"\n{Color.ROJO}[!] Descarga cancelada{Color.FIN}\n")

    print(f"{Color.GRIS}Hasta luego. Tus archivos están en {CARPETA_DESCARGAS}{Color.FIN}")


if __name__ == "__main__":
    main()

import yt_dlp
import os
import sys


DOWNLOADS_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

CARPETA_ACTUAL = os.path.dirname(os.path.abspath(sys.argv[0]))
FFMPEG_PATH = os.path.join(CARPETA_ACTUAL, "ffmpeg", "bin")


def mostrar_banner():
    os.system('cls' if os.name == 'nt' else 'clear')

    banner = r"""
[1;31m
██╗   ██╗██╗██████╗ ██████╗  ██████╗ ██╗    ██╗███╗   ██╗
██║   ██║██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║████╗  ██║
██║   ██║██║██║  ██║██║  ██║██║   ██║██║ █╗ ██║██╔██╗ ██║
╚██╗ ██╔╝██║██║  ██║██║  ██║██║   ██║██║███╗██║██║╚██╗██║
 ╚████╔╝ ██║██████╔╝██████╔╝╚██████╔╝╚███╔███╔╝██║ ╚████║
  ╚═══╝  ╚═╝╚═════╝ ╚═════╝  ╚═════╝  ╚══╝╚══╝ ╚═╝  ╚═══╝

        [ V I D D O W N - Downloader ]
                Created by Nahim
[0m
[1;30m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m
[1;31m Videos se guardan en:[0m [1;37mDESCARGAS[0m
[1;30m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m
"""
    print(banner)


def descargar_1080p(url):
    opciones = {
        'format': '(bv*[height<=1080][ext=mp4]/bv*[height<=1080])'
                  '+(ba[ext=m4a]/ba)/b[height<=1080]',
        'merge_output_format': 'mp4',
        'outtmpl': os.path.join(DOWNLOADS_PATH, '%(title)s.%(ext)s'),
        'noplaylist': True,  
        'ffmpeg_location': FFMPEG_PATH,
        'quiet': False,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            print("\n[1;34m[+] Conectando a YouTube...[0m")
            ydl.download([url])
    except Exception as e:
        print(f"\n[1;31m[!] ERROR: {e}[0m")

# =========================
# MAIN
# =========================
if __name__ == "__main__":
    mostrar_banner()

    print("[1;37m🔗 PEGA EL ENLACE DEL VIDEO:[0m")
    url = input("[1;31m> [0m").strip()

    if url:
        print("\n[1;33m[⌛] Descargando video en 1080p con audio...[0m")
        descargar_1080p(url)
        print("\n[1;32m[✔] PROCESO FINALIZADO[0m")
        print("[1;30m Revisa tu carpeta DESCARGAS[0m")
    else:
        print("\n[1;31m[!] No ingresaste ningún enlace[0m")

    print("\n[1;30mPresiona ENTER para salir de VIDDOWN...[0m")
    input()

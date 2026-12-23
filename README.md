# VIDDOWN

Descarga videos de YouTube con audio, o solo el audio en MP3, y los guarda directo en tu carpeta **Descargas**.

- Video en MP4: 2160p, 1440p, 1080p, 720p, 480p o 360p.
- Solo audio: MP3 a 192 kbps.

Si el video no está disponible en la calidad que elegiste, se baja la mejor que haya por debajo de esa.

## Uso rápido (sin instalar nada)

1. Ve a [Releases](https://github.com/Nahimz/viddown/releases) y baja `viddown.exe`.
2. Ábrelo y pega el enlace del video.
3. Elige si quieres video o solo audio y, si es video, la calidad. Presiona ENTER sin escribir nada para usar la opción por defecto (video en 1080p).
4. Puedes pegar varios enlaces seguidos. Deja la línea vacía para salir.

> Windows puede mostrar un aviso de SmartScreen la primera vez porque el ejecutable no está firmado. Dale a "Más información" → "Ejecutar de todas formas".

## Usarlo con Python

Necesitas Python 3.10 o superior.

```bash
git clone https://github.com/Nahimz/viddown.git
cd viddown
pip install -r requirements.txt
python viddown.py
```

No hace falta instalar nada más: ffmpeg viene con `imageio-ffmpeg` y Deno (que YouTube necesita para no bloquear la descarga) con el paquete `deno`. Si ya los tienes instalados en el sistema, se usan esos.

## Compilar el .exe tú mismo

```bash
build.bat
```

El ejecutable queda en `dist/viddown.exe`.

## Publicar una nueva versión

Cada vez que subes un tag que empieza con `v`, GitHub Actions compila el `.exe` y lo adjunta a una release:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Si deja de funcionar

YouTube cambia seguido y a veces rompe las descargas. Casi siempre se arregla actualizando yt-dlp:

```bash
pip install -U yt-dlp
```

Si usas el `.exe`, baja la última versión de Releases.

## Aviso

Úsalo solo con videos que tengas derecho a descargar.

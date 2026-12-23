# VIDDOWN

Descarga videos de YouTube en 1080p con audio y los guarda directo en tu carpeta **Descargas**.

## Uso rápido (sin instalar nada)

1. Ve a [Releases](https://github.com/Nahimz/viddown/releases) y baja `viddown.exe`.
2. Ábrelo, pega el enlace del video y presiona ENTER.
3. Puedes pegar varios enlaces seguidos. Deja la línea vacía para salir.

> Windows puede mostrar un aviso de SmartScreen la primera vez porque el ejecutable no está firmado. Dale a "Más información" → "Ejecutar de todas formas".

## Usarlo con Python

Necesitas Python 3.9 o superior.

```bash
git clone https://github.com/Nahimz/viddown.git
cd viddown
pip install -r requirements.txt
python viddown.py
```

No hace falta instalar ffmpeg aparte: viene incluido con `imageio-ffmpeg`. Si ya tienes ffmpeg en el sistema, se usa ese.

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

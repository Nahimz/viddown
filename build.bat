@echo off
pip install -r requirements.txt pyinstaller
python -c "import deno, shutil; shutil.copy(deno.find_deno_bin(), 'deno.exe')"
pyinstaller --onefile --console --name viddown --collect-all imageio_ffmpeg --collect-all yt_dlp_ejs --add-binary "deno.exe;." viddown.py
echo.
echo El ejecutable quedo en dist\viddown.exe
pause

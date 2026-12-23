@echo off
pip install -r requirements.txt pyinstaller
pyinstaller --onefile --console --name viddown --collect-all imageio_ffmpeg viddown.py
echo.
echo El ejecutable quedo en dist\viddown.exe
pause

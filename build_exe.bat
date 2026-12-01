@echo off
REM BTAOo - script to build the .exe (run on Windows, Python 3.9+ required)
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
python lan_messenger.py --make-icon
pyinstaller --onefile --noconsole --name BTAOo --icon btaoo.ico --hidden-import winsound --hidden-import winreg lan_messenger.py
echo.
echo Done: dist\BTAOo.exe
pause

@echo off
REM LAN Messenger - script to build the .exe (run on Windows, Python 3.9+ required)
python -m pip install --upgrade pip
pip install -r requirements.txt pyinstaller
pyinstaller --onefile --noconsole --name LANMessenger --hidden-import winsound --hidden-import winreg lan_messenger.py
echo.
echo Done: dist\LANMessenger.exe
pause

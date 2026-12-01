@echo off
REM BTAOo - build the loader exe on Windows (Python 3.9+ required)
python -m pip install --upgrade pip
pip install -r requirements.txt
pyinstaller --onefile --noconsole --name BTAOo --icon btaoo.ico --hidden-import winsound --hidden-import winreg --hidden-import PIL._tkinter_finder loader.py
echo.
echo Done: dist\BTAOo.exe
pause

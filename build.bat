@echo off
rem Builds dist\TubeLoader.exe - a single file with Python and the UI bundled in.
rem Needs Python 3.9+ on the BUILD machine only; the finished exe needs nothing.
cd /d "%~dp0"
rem A clean environment keeps unrelated packages (numpy, Pillow...) on this PC out of the exe
python -m venv --clear build\venv-win || exit /b 1
set "PY=build\venv-win\Scripts\python.exe"
"%PY%" -m pip install --quiet --upgrade pyinstaller pywebview || exit /b 1
"%PY%" version_info.py build\version_info.txt || exit /b 1
"%PY%" -m PyInstaller --noconfirm --clean --onefile --noconsole --name TubeLoader --icon icon.ico --version-file build\version_info.txt ^
  --add-data "ui;ui" TubeLoader.pyw || exit /b 1
echo.
echo Built: %~dp0dist\TubeLoader.exe

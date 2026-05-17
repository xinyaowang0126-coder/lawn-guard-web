@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 serve.py
  goto :done
)

where python >nul 2>nul
if %ERRORLEVEL%==0 (
  python serve.py
  goto :done
)

echo Python was not found. Install Python or run this folder from any local HTTP server.
pause

:done
endlocal


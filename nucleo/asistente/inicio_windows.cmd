@echo off
rem El Profeta al iniciar Windows (2-dic-2026): arranca CALLADO (sin tele ni saludo), escuchando el Mic WiFi.
rem Lo lanza «Profeta_inicio.vbs» de la carpeta Inicio de Windows, en una ventana oculta. «Profeta» por voz o la skill
rem profeta-tv lo traen a la tele. Bitácora: nucleo\asistente\inicio_windows.log
cd /d C:\FabricaAnimaciones
rem espera a que la red, el CABLE de VB-Audio y la sesión de Claude estén listos
timeout /t 60 /nobreak >nul
netstat -ano | findstr /r /c:":8796 .*LISTENING" >nul && exit /b 0
set PYTHONIOENCODING=utf-8
echo. >> nucleo\asistente\inicio_windows.log
echo ==== %date% %time% inicio de Windows ==== >> nucleo\asistente\inicio_windows.log
"C:\Users\jaire\AppData\Local\Programs\Python\Python310\python.exe" fab.py asistente --callado --no-abrir >> nucleo\asistente\inicio_windows.log 2>&1

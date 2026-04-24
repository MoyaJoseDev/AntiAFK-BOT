@echo off
echo Creando entorno virtual...
python -m venv venv

echo Activando entorno e instalando dependencias...
call venv\Scripts\activate
pip install -r requirements.txt

echo Ejecutando el bot...
python bot.py
pause
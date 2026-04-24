#!/bin/bash
echo "Creando entorno virtual..."
python3 -m venv venv

echo "Activando entorno e instalando dependencias..."
source venv/bin/activate
pip install -r requirements.txt

echo "Ejecutando el bot..."
# Nota: En Linux, 'keyboard' suele requerir privilegios de root
sudo ./venv/bin/python3 bot.py
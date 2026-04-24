import os
import sys
import subprocess
import platform

def setup_and_run():
    # 1. Definir nombres de carpetas y comandos según el SO
    sistema = platform.system()
    venv_dir = "venv"
    
    if sistema == "Windows":
        python_executable = os.path.join(venv_dir, "Scripts", "python.exe")
        pip_executable = os.path.join(venv_dir, "Scripts", "pip.exe")
    else:  # Linux / macOS
        python_executable = os.path.join(venv_dir, "bin", "python")
        pip_executable = os.path.join(venv_dir, "bin", "pip")

    # 2. Crear entorno virtual si no existe
    if not os.path.exists(venv_dir):
        print(f"[*] Creando entorno virtual en {sistema}...")
        subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
    
    # 3. Instalar/Actualizar dependencias
    print("[*] Verificando dependencias...")
    subprocess.check_call([pip_executable, "install", "-r", "requirements.txt"])

    # 4. Ejecutar el script principal (bot.py)
    print(f"[*] Iniciando el bot en {sistema}...")
    
    # En Linux, keyboard necesita privilegios de root para el teclado global
    if sistema != "Windows" and os.geteuid() != 0:
        print("\n[!] AVISO: En Linux es posible que necesites ejecutar este script con 'sudo'.")
        # Intentar relanzar con sudo si es necesario
        subprocess.call(["sudo", python_executable, "bot.py"])
    else:
        subprocess.call([python_executable, "bot.py"])

if __name__ == "__main__":
    try:
        setup_and_run()
    except Exception as e:
        print(f"Error: {e}")
import keyboard
import pydirectinput
import time
import platform
import sys

# Manejo de sonidos multiplataforma
try:
    if platform.system() == "Windows":
        import winsound
        def sonar(frecuencia, duracion):
            winsound.Beep(frecuencia, duracion)
    else:
        # En Linux/macOS usamos el carácter de campana del sistema
        def sonar(frecuencia, duracion):
            sys.stdout.write('\a')
            sys.stdout.flush()
except Exception:
    # Si algo falla con el audio, el bot sigue funcionando en silencio
    def sonar(frecuencia, duracion):
        pass

def sonido_activar():
    print(">> BOT ACTIVADO")
    sonar(1000, 200) # Agudo

def sonido_pausar():
    print("|| BOT EN PAUSA")
    sonar(500, 200)  # Grave

ejecutando = False

print(f"--- BOT ANTI-AFK ROBLOX ({platform.system()}) ---")
print("L -> Iniciar | P -> Pausar | ESC -> Salir")

try:
    while True:
        # Lógica de Inicio (Tecla L)
        if keyboard.is_pressed('l'):
            if not ejecutando:
                ejecutando = True
                sonido_activar()
                time.sleep(0.5)

        # Lógica de Pausa (Tecla P)
        if keyboard.is_pressed('p'):
            if ejecutando:
                ejecutando = False
                sonido_pausar()
                time.sleep(0.5)

        # Lógica de Movimiento
        if ejecutando:
            # Caminar adelante
            pydirectinput.keyDown('w')
            time.sleep(0.2) 
            pydirectinput.keyUp('w')
            
            # Pequeña espera entre acciones
            time.sleep(2) 
            
            # Caminar atrás
            if ejecutando: # Re-verificar por si se pausó durante la espera
                pydirectinput.keyDown('s')
                time.sleep(0.2)
                pydirectinput.keyUp('s')
            
            # Ciclo de espera de 5 segundos con detección de pausa rápida
            for _ in range(5):
                if keyboard.is_pressed('p') or not ejecutando:
                    break
                time.sleep(1)

        # Salida del script
        if keyboard.is_pressed('esc'):
            print("Cerrando proceso...")
            break

except Exception as e:
    print(f"Ocurrió un error: {e}")
import psutil
import os
import time                                                                          #VERSION 1.0

def mostrar_desempenho():
    try:
        while True:
                                                            
            os.system('cls' if os.name == 'nt' else 'clear')
            
            print("=== MONITOR DE SISTEMA PYTHON ===")
            
                                                             # CPU: Porcentagem de uso por núcleo
            uso_cpu = psutil.cpu_percent(interval=1)
            print(f"Uso de CPU: {uso_cpu}%")
            
                                                                           # Memória RAM
            memoria = psutil.virtual_memory()
            print(f"Memória RAM: {memoria.percent}% (Usado: {memoria.used / (1024**3):.2f} GB / Total: {memoria.total / (1024**3):.2f} GB)")
            
                                                                     # Disco
            disco = psutil.disk_usage('/')
            print(f"Espaço em Disco: {disco.percent}% usado")
            
                                                                # Bateria (se for depemdemdo)
            bateria = psutil.sensors_battery()
            if bateria:
                status = "Carregando" if bateria.power_plugged else "Descarregando"
                print(f"Bateria: {bateria.percent}% ({status})")
            
            print("\nAssperte Ctrl+C para parar...")
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")

mostrar_desempenho()



import os
import time
import psutil


def barra_progresso(porcentagem: float, largura: int = 20) -> str:
    """Gera uma barra de progresso em texto."""                                  #versão 1.5
    porcentagem = max(0.0, min(100.0, porcentagem))
    preenchido = int((porcentagem / 100) * largura)
    return f"[{'#' * preenchido}{'-' * (largura - preenchido)}] {porcentagem:5.1f}%"


def obter_caminho_disco() -> str:
    """Retorna a raiz do sistema de forma compatível com Windows e Unix."""
    return "C:\\" if os.name == "nt" else "/"


def mostrar_desempenho(intervalo: float = 1.0) -> None:
    """Exibe CPU, RAM, disco e bateria no terminal em tempo real."""
    caminho_disco = obter_caminho_disco()

    # Primeira leitura para inicializar o cálculo diferencial de CPU do psutil
    psutil.cpu_percent(interval=None)

    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")

            uso_cpu = psutil.cpu_percent(interval=None)
            cpu_por_nucleo = psutil.cpu_percent(interval=None, percpu=True)

            memoria = psutil.virtual_memory()
            ram_usada_gb = memoria.used / (1024**3)
            ram_total_gb = memoria.total / (1024**3)

            disco = psutil.disk_usage(caminho_disco)
            disco_usado_gb = disco.used / (1024**3)
            disco_total_gb = disco.total / (1024**3)

            bateria = psutil.sensors_battery()

            print("=== MONITOR DE SISTEMA PYTHON ===\n")
            print(f"CPU Total : {barra_progresso(uso_cpu)}")
            if cpu_por_nucleo:
                nucleos_fmt = " | ".join(
                    f"N{i}: {uso:4.1f}%" for i, uso in enumerate(cpu_por_nucleo)
                )
                print(f"Núcleos   : {nucleos_fmt}")

            print(
                f"\nRAM       : {barra_progresso(memoria.percent)} "
                f"({ram_usada_gb:.2f} GB / {ram_total_gb:.2f} GB)"
            )

            print(
                f"Disco ({caminho_disco}) : {barra_progresso(disco.percent)} "
                f"({disco_usado_gb:.1f} GB / {disco_total_gb:.1f} GB)"
            )

            if bateria is not None:
                status = "Carregando" if bateria.power_plugged else "Descarregando"
                print(f"Bateria   : {barra_progresso(bateria.percent)} ({status})")
            else:
                print("Bateria   : Não disponível / Desktop")

            print("\nPressione Ctrl+C para parar...")
            time.sleep(intervalo)

    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")


if __name__ == "__main__":
    mostrar_desempenho()

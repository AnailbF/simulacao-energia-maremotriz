import time
import random
import csv
from datetime import datetime
import matplotlib.pyplot as plt


class SensorVoltagem:
    def medir(self):
        return round(120.0 + random.uniform(-8, 8), 2)
    def encerrar(self):
        print("✅ Sensor de voltagem encerrado.")


class SensorCorrente:
    def medir(self):
        return round(570.0 + random.uniform(-25, 25), 2)
    def encerrar(self):
        print("✅ Sensor de corrente encerrado.")


def iniciar_sensor_voltagem():
    print("🔌 Inicializando sensor de voltagem...")
    return SensorVoltagem()


def iniciar_sensor_corrente():
    print("🔌 Inicializando sensor de corrente...")
    return SensorCorrente()


def simular_variacao_mare(tempo_decorrido, duracao_total):
    """Simula variação de maré (sinusoidal + ruído)."""
    fase = (tempo_decorrido / duracao_total) * 4 * 3.14159
    fator = 1.0 + 0.4 * (1 + 0.7 * (1 + abs((fase % (2 * 3.14159)) - 3.14159) / 3.14159 - 1))
    return max(0.6, min(1.4, fator + random.uniform(-0.08, 0.08)))


def plotar_graficos(dados, duracao_medicao):
    """Gera e salva 4 gráficos da medição."""
    tempos = [d["tempo_decorrido_s"] for d in dados]
    voltagens = [d["voltagem_V"] for d in dados]
    correntes = [d["corrente_A"] for d in dados]
    potencias = [d["potencia_W"] for d in dados]
    energias = [d["energia_acumulada_J"] for d in dados]
    fatores = [d["fator_mare"] for d in dados]

    plt.figure(figsize=(15, 10))

    plt.subplot(2, 2, 1)
    plt.plot(tempos, voltagens, "b-", label="Voltagem (V)", linewidth=2)
    plt.plot(tempos, correntes, "r-", label="Corrente (A)", linewidth=2)
    plt.title("Voltagem e Corrente")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Valores")
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 2, 2)
    plt.plot(tempos, potencias, "g-", label="Potência (W)", linewidth=2)
    plt.title("Potência Instantânea")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Potência (W)")
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 2, 3)
    plt.plot(tempos, energias, "purple", label="Energia Acumulada (J)", linewidth=2.5)
    plt.title("Energia Acumulada")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Energia (J)")
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 2, 4)
    plt.plot(tempos, fatores, "orange", label="Fator da Maré", linewidth=2)
    plt.axhline(y=1.0, color="gray", linestyle="--")
    plt.title("Variação da Maré")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Fator")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.suptitle(f"Energia Maremotriz - Duração: {duracao_medicao} segundos", fontsize=14, y=1.02)

    nome_grafico = f"grafico_maremotriz_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png"
    plt.savefig(nome_grafico, dpi=300, bbox_inches="tight")
    print(f"📊 Gráfico salvo: {nome_grafico}")
    plt.show()


def medir_energia_maremotriz(duracao_medicao=60, intervalo=2, salvar_csv=True, gerar_graficos=True):
    sensor_voltagem = iniciar_sensor_voltagem()
    sensor_corrente = iniciar_sensor_corrente()
    
    energia_total = 0.0
    tempo_inicial = time.time()
    leituras = 0
    dados = []

    print(f"\n🌊 Iniciando medição com simulação de marés ({duracao_medicao}s)...\n")

    while (time.time() - tempo_inicial) < duracao_medicao:
        tempo_decorrido = time.time() - tempo_inicial
        fator_mare = simular_variacao_mare(tempo_decorrido, duracao_medicao)
        
        voltagem = round(sensor_voltagem.medir() * fator_mare, 2)
        corrente = round(sensor_corrente.medir() * fator_mare, 2)
        
        potencia = voltagem * corrente
        energia_incremental = potencia * intervalo
        energia_total += energia_incremental
        leituras += 1

        timestamp = datetime.now().strftime("%H:%M:%S")

        print(f"🌊 {timestamp} | Leitura {leituras:2d} | Maré: {fator_mare:.2f}x | "
              f"V: {voltagem:6.2f}V | I: {corrente:6.2f}A | "
              f"P: {potencia:8.2f}W | E: {energia_incremental:7.2f}J")

        dados.append({
            "timestamp": timestamp,
            "tempo_decorrido_s": round(tempo_decorrido, 1),
            "fator_mare": round(fator_mare, 3),
            "voltagem_V": voltagem,
            "corrente_A": corrente,
            "potencia_W": round(potencia, 2),
            "energia_incremental_J": round(energia_incremental, 2),
            "energia_acumulada_J": round(energia_total, 2)
        })

        time.sleep(intervalo)

    sensor_voltagem.encerrar()
    sensor_corrente.encerrar()

    if salvar_csv:
        nome_csv = f"medicao_maremotriz_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"
        with open(nome_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=dados[0].keys())
            writer.writeheader()
            writer.writerows(dados)
        print(f"💾 CSV salvo: {nome_csv}")

    if gerar_graficos and dados:
        plotar_graficos(dados, duracao_medicao)

    print("\n" + "="*80)
    print("📊 RELATÓRIO FINAL")
    print("="*80)
    print(f"Energia total : {energia_total:,.2f} J  |  {energia_total/3600:,.2f} Wh  |  {energia_total/3_600_000:,.3f} kWh")
    print(f"Potência média: {energia_total/duracao_medicao:,.2f} W")
    print("="*80)


if __name__ == "__main__":
    medir_energia_maremotriz(duracao_medicao=60, intervalo=2)

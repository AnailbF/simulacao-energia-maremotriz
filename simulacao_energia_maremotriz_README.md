# Simulação de Geração de Energia Maremotriz

## Visão Geral

Este projeto simula a geração de energia a partir de fontes maremotrizes, utilizando sensores virtuais de voltagem e corrente. Ele incorpora uma simulação dinâmica da variação da maré, que afeta a eficiência da geração de energia, e fornece ferramentas para visualização e análise dos dados coletados.

## Funcionalidades

-   **Sensores Virtuais:** Simula a leitura de voltagem e corrente em tempo real.
-   **Variação Dinâmica da Maré:** Inclui um modelo que simula a variação sinusoidal da maré com ruído, influenciando as leituras dos sensores.
-   **Cálculo de Potência e Energia:** Calcula a potência instantânea e a energia acumulada ao longo do tempo da simulação.
-   **Registro de Dados:** Salva todas as medições em um arquivo CSV para análise posterior.
-   **Visualização Gráfica:** Gera e exibe gráficos detalhados de voltagem, corrente, potência, energia acumulada e fator da maré.
-   **Relatório Final:** Apresenta um resumo da energia total gerada e da potência média.

## Como Funciona

O script `simulacao_energia_maremotriz.py` executa os seguintes passos:

1.  **Inicialização:** Sensores de voltagem e corrente são inicializados.
2.  **Loop de Medição:** Durante a `duracao_medicao` (em segundos), o script:
    -   Calcula o `fator_mare` com base no tempo decorrido.
    -   Ajusta as leituras dos sensores de voltagem e corrente pelo `fator_mare`.
    -   Calcula a potência e a energia incremental.
    -   Registra os dados (timestamp, leituras, fator da maré, potência, energia).
    -   Aguarda um `intervalo` de tempo antes da próxima leitura.
3.  **Encerramento:** Os sensores são encerrados.
4.  **Exportação:** Os dados são salvos em um arquivo CSV.
5.  **Visualização:** Quatro gráficos são gerados para visualizar os dados de voltagem/corrente, potência, energia acumulada e fator da maré.
6.  **Relatório:** Um relatório final é impresso com a energia total e a potência média.

## Configuração

Você pode ajustar os seguintes parâmetros no script `simulacao_energia_maremotriz.py`:

-   `duracao_medicao`: Duração total da simulação em segundos (padrão: 60).
-   `intervalo`: Intervalo entre as leituras dos sensores em segundos (padrão: 2).
-   `salvar_csv`: Booleano para salvar os dados em CSV (padrão: `True`).
-   `gerar_graficos`: Booleano para gerar os gráficos (padrão: `True`).

## Tecnologias Utilizadas

-   Python
-   `pandas` (para manipulação de dados, embora não explicitamente usado para DataFrame, a estrutura de dados é compatível)
-   `matplotlib` (para visualização gráfica)

## Uso

Para executar o script, certifique-se de ter as bibliotecas necessárias instaladas (`matplotlib`).

```bash
python simulacao_energia_maremotriz.py
```

Este projeto é ideal para demonstrar conceitos de simulação, coleta e análise de dados em tempo real, com aplicação em energias renováveis e sistemas de monitoramento.

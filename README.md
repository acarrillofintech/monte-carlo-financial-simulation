# Monte Carlo Financial Simulation

Simulación Monte Carlo para proyección de inversiones, análisis cuantitativo de riesgos, Value at Risk (VaR) y Conditional Value at Risk (CVaR) mediante Python.

Monte Carlo simulation for investment forecasting, quantitative risk analysis, Value at Risk (VaR), and Conditional Value at Risk (CVaR) using Python.

---

## Español

### Descripción

Este proyecto utiliza Movimiento Browniano Geométrico para generar 10,000 posibles trayectorias de una inversión.

La distribución de valores finales permite estimar el rendimiento esperado y analizar el riesgo mediante métricas como:

- Ganancia esperada.
- Probabilidad de pérdida.
- Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Percentiles 5, 50 y 95.

El proyecto combina matemáticas financieras, probabilidad, simulación numérica, visualización de datos, pruebas automatizadas e ingeniería de software.

### Resultados principales

La configuración base utiliza una inversión inicial de **$10,000**, un retorno anual esperado del **8%**, una volatilidad anual del **20%** y un horizonte de **5 años**.

| Métrica | Resultado |
|---|---:|
| Simulaciones | 10,000 |
| Inversión inicial | $10,000.00 |
| Valor final promedio | $14,939.26 |
| Mediana final | $13,569.28 |
| Ganancia esperada | $4,939.26 |
| Probabilidad de pérdida | 25.16% |
| VaR al 95% | $3,552.70 |
| CVaR al 95% | $4,531.35 |
| Percentil 5 | $6,447.30 |
| Percentil 95 | $28,349.97 |

Los resultados son reproducibles porque el modelo utiliza una semilla aleatoria fija.

### Modelo matemático

La inversión se modela mediante Movimiento Browniano Geométrico:

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
$$

La versión discreta utilizada en la simulación es:

$$
S_{t+\Delta t}
=
S_t
\exp
\left[
\left(
\mu-\frac{\sigma^2}{2}
\right)\Delta t
+
\sigma\sqrt{\Delta t}\,Z_t
\right]
$$

donde:

- $S_t$ es el valor de la inversión.
- $\mu$ es el retorno anual esperado.
- $\sigma$ es la volatilidad anual.
- $\Delta t$ es el tamaño del paso temporal.
- $Z_t$ es una variable aleatoria normal estándar.

La explicación matemática completa se encuentra en [docs/methodology.md](docs/methodology.md).

### Visualizaciones

#### Trayectorias simuladas

![Monte Carlo simulation paths](results/figures/simulation_paths.png)

#### Distribución de valores finales

![Terminal value distribution](results/figures/terminal_distribution.png)

#### Bandas percentiles

![Percentile bands](results/figures/percentile_bands.png)

### Notebook

El notebook presenta el proyecto como un análisis académico y reproducible, combinando:

- Explicación matemática.
- Configuración del modelo.
- Ejecución de la simulación.
- Cálculo de métricas.
- Visualizaciones.
- Interpretación de resultados.
- Conclusiones.

Puedes abrirlo en:

[notebooks/monte_carlo_analysis.ipynb](notebooks/monte_carlo_analysis.ipynb)

### Estructura del proyecto

```text
monte-carlo-financial-simulation/
├── docs/
│   └── methodology.md
├── notebooks/
│   └── monte_carlo_analysis.ipynb
├── results/
│   └── figures/
│       ├── simulation_paths.png
│       ├── terminal_distribution.png
│       └── percentile_bands.png
├── src/
│   ├── risk_metrics.py
│   ├── simulation.py
│   └── visualization.py
├── tests/
│   ├── test_risk_metrics.py
│   └── test_simulation.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

### Responsabilidad de los módulos

| Archivo | Responsabilidad |
|---|---|
| `src/simulation.py` | Genera las trayectorias mediante Movimiento Browniano Geométrico. |
| `src/risk_metrics.py` | Calcula rendimiento, probabilidad de pérdida, VaR, CVaR y percentiles. |
| `src/visualization.py` | Genera y guarda los gráficos. |
| `tests/test_simulation.py` | Prueba el modelo y la validación de parámetros. |
| `tests/test_risk_metrics.py` | Verifica las métricas mediante resultados conocidos. |
| `docs/methodology.md` | Documenta el fundamento matemático. |
| `notebooks/monte_carlo_analysis.ipynb` | Presenta el análisis interactivo. |

### Instalación

#### 1. Clonar el repositorio

```bash
git clone https://github.com/acarrillofintech/monte-carlo-financial-simulation.git
cd monte-carlo-financial-simulation
```

#### 2. Crear el entorno virtual

En Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. Instalar las dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Ejecución

Para ejecutar la simulación completa:

```bash
python -m src.simulation
```

Los resultados se muestran en la terminal y las imágenes se guardan en:

```text
results/figures/
```

### Pruebas automatizadas

Para ejecutar todas las pruebas:

```bash
python -m pytest -v
```

El proyecto contiene **18 pruebas automatizadas** para verificar:

- Dimensiones de la simulación.
- Valor inicial de las trayectorias.
- Positividad de los valores simulados.
- Reproducibilidad.
- Validación de parámetros.
- Exactitud de VaR y CVaR.
- Probabilidad de pérdida.
- Tipos de datos de las métricas.

### Limitaciones

El modelo supone que:

- El retorno esperado permanece constante.
- La volatilidad permanece constante.
- Los rendimientos logarítmicos siguen una distribución normal.
- Los eventos extremos y saltos de mercado no se modelan directamente.
- No existen costos de transacción, impuestos ni restricciones de liquidez.

Estas hipótesis simplifican el comportamiento real de los mercados financieros.

---

## English

### Overview

This project uses Geometric Brownian Motion to generate 10,000 possible investment paths.

The terminal-value distribution is used to estimate expected performance and analyze downside risk through:

- Expected profit.
- Probability of loss.
- Value at Risk.
- Conditional Value at Risk.
- 5th, 50th, and 95th percentiles.

The project combines financial mathematics, probability, numerical simulation, data visualization, automated testing, and software engineering.

### Baseline configuration

| Parameter | Value |
|---|---:|
| Initial investment | $10,000 |
| Expected annual return | 8% |
| Annual volatility | 20% |
| Investment horizon | 5 years |
| Simulations | 10,000 |
| Steps per year | 252 |
| Random seed | 42 |

### Risk interpretation

The baseline simulation produced an estimated probability of loss of **25.16%**.

The 95% VaR was approximately **$3,552.70**, representing the loss threshold associated with the lower 5% of simulated outcomes.

The 95% CVaR was approximately **$4,531.35**, representing the average loss among the worst 5% of scenarios.

### Reproducibility

The fixed random seed produces consistent results across executions. The source code, notebook, mathematical methodology, tests, and generated figures are included in the repository.

To reproduce the analysis:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m src.simulation
```

### Technologies

- Python
- NumPy
- Matplotlib
- Seaborn
- Jupyter
- pytest
- Git and GitHub

### Possible extensions

Future versions may include:

- Historical estimation of return and volatility.
- Multiple correlated assets.
- Portfolio simulation.
- GARCH volatility.
- Jump-diffusion models.
- Stress testing.
- VaR backtesting.
- Interactive financial dashboards.

---

## Author

**Alex Carrillo**

Financial Mathematics, Quantitative Finance, Risk Analytics, and Software Engineering.

## License

This project is distributed under the terms of the repository's [LICENSE](LICENSE).

## Disclaimer

This project is intended exclusively for educational, academic, and analytical purposes.

The results are based on simulated data and simplified assumptions. They do not constitute financial, investment, legal, or professional advice.

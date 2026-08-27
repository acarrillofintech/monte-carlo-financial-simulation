# Mathematical Methodology

## Monte Carlo Financial Simulation Using Geometric Brownian Motion

## 1. Purpose

This project uses Monte Carlo simulation to estimate the possible future values and downside risk of an investment.

Instead of predicting a single future value, the model generates thousands of possible investment paths. The resulting distribution is used to estimate expected performance, probability of loss, Value at Risk, Conditional Value at Risk, and selected percentiles.

The project is intended to demonstrate the application of financial mathematics, probability, numerical simulation, and Python programming.

---

## 2. Geometric Brownian Motion

The investment value is modeled using Geometric Brownian Motion (GBM).

The stochastic differential equation is:

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
$$

where:

- $S_t$ is the investment value at time $t$.
- $\mu$ is the expected annual return.
- $\sigma$ is the annual volatility.
- $W_t$ is a standard Wiener process.
- $dW_t$ represents a random Brownian motion increment.

The model assumes that percentage changes in the investment value contain a deterministic component and a random component.

---

## 3. Analytical Solution

The analytical solution of the Geometric Brownian Motion equation is:

$$
S_t =
S_0
\exp
\left[
\left(
\mu-\frac{\sigma^2}{2}
\right)t
+
\sigma W_t
\right]
$$

where $S_0$ represents the initial investment value.

The term:

$$
\left(\mu-\frac{\sigma^2}{2}\right)t
$$

is the adjusted drift, while:

$$
\sigma W_t
$$

represents the stochastic component.

The adjustment $-\sigma^2/2$ appears because the process is expressed in exponential form and follows from Itô's lemma.

---

## 4. Discrete Simulation Model

For numerical simulation, the investment horizon is divided into small time intervals of length $\Delta t$.

The discrete model is:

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

where:

$$
Z_t \sim N(0,1)
$$

Each $Z_t$ is an independent random variable drawn from the standard normal distribution.

The simulation uses:

$$
\Delta t = \frac{T}{N}
$$

where:

- $T$ is the investment horizon in years.
- $N$ is the total number of time steps.

With 252 steps per year, each step approximately represents one trading day.

---

## 5. Baseline Parameters

The baseline simulation uses the following parameters:

| Parameter | Symbol | Value |
|---|---:|---:|
| Initial investment | $S_0$ | \$10,000 |
| Expected annual return | $\mu$ | 8% |
| Annual volatility | $\sigma$ | 20% |
| Investment horizon | $T$ | 5 years |
| Simulations | $M$ | 10,000 |
| Steps per year | — | 252 |
| Random seed | — | 42 |

The fixed random seed makes the results reproducible. Running the simulation again with the same parameters and seed produces the same paths.

---

## 6. Monte Carlo Procedure

The simulation follows these steps:

1. Validate the model parameters.
2. Divide the investment horizon into discrete time intervals.
3. Generate independent standard normal random shocks.
4. Calculate the drift and diffusion components.
5. Calculate the logarithmic return for every time step.
6. Accumulate the logarithmic returns over time.
7. Transform the cumulative returns into investment values.
8. Repeat the process for 10,000 simulated paths.
9. Extract the terminal value from every path.
10. Calculate performance and risk metrics from the terminal distribution.

For simulation $i$, the terminal value is denoted as:

$$
S_T^{(i)}
$$

The complete terminal distribution is:

$$
S_T^{(1)}, S_T^{(2)}, \ldots, S_T^{(M)}
$$

---

## 7. Expected Final Value

The expected final value is estimated using the arithmetic mean of the simulated terminal values:

$$
\widehat{E}[S_T]
=
\frac{1}{M}
\sum_{i=1}^{M}
S_T^{(i)}
$$

For the baseline simulation:

$$
\widehat{E}[S_T]
\approx \$14{,}939.26
$$

This is the average terminal investment value across the 10,000 scenarios.

---

## 8. Expected Profit

Expected profit is calculated as:

$$
\text{Expected Profit}
=
\widehat{E}[S_T] - S_0
$$

For the baseline scenario:

$$
\$14{,}939.26 - \$10{,}000
=
\$4{,}939.26
$$

A positive expected profit does not guarantee that every simulated scenario will be profitable.

---

## 9. Probability of Loss

A loss occurs when the terminal value is lower than the initial investment:

$$
S_T^{(i)} < S_0
$$

The probability of loss is estimated as:

$$
\widehat{P}(S_T < S_0)
=
\frac{
\sum_{i=1}^{M}
\mathbf{1}
\left(
S_T^{(i)} < S_0
\right)
}{M}
$$

where $\mathbf{1}(\cdot)$ is an indicator function.

For the baseline scenario:

$$
\widehat{P}(S_T < S_0)
=
25.16\%
$$

This means that approximately 25 out of every 100 simulated scenarios end below the initial investment.

---

## 10. Percentiles

The project calculates the 5th, 50th, and 95th percentiles of the terminal distribution.

### 5th percentile

Only approximately 5% of simulated terminal values fall below this value:

$$
Q_{0.05}(S_T)
\approx \$6{,}447.30
$$

### 50th percentile

The 50th percentile is the median:

$$
Q_{0.50}(S_T)
\approx \$13{,}569.28
$$

Half of the simulated outcomes are below the median and half are above it.

### 95th percentile

Approximately 95% of the terminal values fall below:

$$
Q_{0.95}(S_T)
\approx \$28{,}349.97
$$

Percentiles describe the distribution of results without assuming that it is symmetric.

---

## 11. Value at Risk

Value at Risk at the 95% confidence level is calculated from the 5th percentile of terminal investment values.

The model defines VaR as:

$$
\operatorname{VaR}_{95\%}
=
S_0 - Q_{0.05}(S_T)
$$

For the baseline scenario:

$$
\operatorname{VaR}_{95\%}
=
\$10{,}000 - \$6{,}447.30
=
\$3{,}552.70
$$

Interpretation:

> With a 95% confidence level, the simulated loss is not expected to exceed approximately \$3,552.70 over the five-year horizon.

Equivalently, approximately 5% of simulated outcomes produce a loss greater than this amount.

---

## 12. Conditional Value at Risk

Conditional Value at Risk estimates the average loss among the worst 5% of simulated outcomes.

First, the lower-tail scenarios are identified:

$$
S_T^{(i)}
\leq
Q_{0.05}(S_T)
$$

The average terminal value within that tail is:

$$
\overline{S}_{T,\text{tail}}
=
E
\left[
S_T
\mid
S_T
\leq
Q_{0.05}(S_T)
\right]
$$

CVaR is calculated as:

$$
\operatorname{CVaR}_{95\%}
=
S_0 -
\overline{S}_{T,\text{tail}}
$$

For the baseline scenario:

$$
\operatorname{CVaR}_{95\%}
\approx
\$4{,}531.35
$$

Interpretation:

> When the simulated result falls within the worst 5% of outcomes, the average estimated loss is approximately \$4,531.35.

CVaR provides information about the severity of losses beyond the VaR threshold.

---

## 13. Results Summary

| Metric | Result |
|---|---:|
| Initial investment | \$10,000.00 |
| Expected final value | \$14,939.26 |
| Expected profit | \$4,939.26 |
| Probability of loss | 25.16% |
| Value at Risk (95%) | \$3,552.70 |
| Conditional Value at Risk (95%) | \$4,531.35 |
| 5th percentile | \$6,447.30 |
| Median | \$13,569.28 |
| 95th percentile | \$28,349.97 |

These values depend on the selected parameters and should not be interpreted as guaranteed future results.

---

## 14. Model Assumptions

Geometric Brownian Motion assumes that:

1. Returns are continuously compounded.
2. Logarithmic returns follow a normal distribution.
3. Expected return remains constant.
4. Volatility remains constant.
5. Random shocks are independent.
6. Investment values remain positive.
7. Markets are sufficiently liquid.
8. Transaction costs and taxes are ignored.
9. The model does not include cash flows or portfolio rebalancing.

These assumptions make the model mathematically convenient but simplify real financial-market behavior.

---

## 15. Model Limitations

Real financial markets may exhibit characteristics not represented by standard GBM:

- Volatility clustering.
- Sudden price jumps.
- Heavy-tailed return distributions.
- Changing expected returns.
- Changing volatility.
- Correlation between observations.
- Liquidity restrictions.
- Transaction costs.
- Macroeconomic and political shocks.

Consequently, Monte Carlo results depend strongly on the quality of the assumptions and input parameters.

Possible future extensions include:

- Historical parameter estimation.
- Time-varying volatility.
- GARCH volatility models.
- Jump-diffusion processes.
- Multiple correlated assets.
- Portfolio rebalancing.
- Stress testing.
- Backtesting of VaR estimates.

---

## 16. Reproducibility

The project uses a fixed random seed:

```python
seed = 42
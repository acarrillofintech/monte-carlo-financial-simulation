"""Monte Carlo simulation using Geometric Brownian Motion."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from src.risk_metrics import calculate_risk_metrics


@dataclass(frozen=True)
class SimulationConfig:
    """Parameters used by the financial simulation."""

    initial_value: float = 10_000.0
    annual_return: float = 0.08
    annual_volatility: float = 0.20
    years: float = 5.0
    simulations: int = 10_000
    steps_per_year: int = 252
    seed: int | None = 42

    def validate(self) -> None:
        """Validate the simulation parameters."""

        if self.initial_value <= 0:
            raise ValueError("Initial value must be greater than zero.")

        if self.annual_volatility < 0:
            raise ValueError("Annual volatility cannot be negative.")

        if self.years <= 0:
            raise ValueError("Years must be greater than zero.")

        if self.simulations <= 0:
            raise ValueError("Simulations must be greater than zero.")

        if self.steps_per_year <= 0:
            raise ValueError("Steps per year must be greater than zero.")


def simulate_gbm(
    config: SimulationConfig,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """
    Simulate investment paths using Geometric Brownian Motion.

    The model is:

        S(t + dt) = S(t) * exp(
            (mu - 0.5 * sigma²) * dt
            + sigma * sqrt(dt) * Z
        )

    Returns:
        A tuple containing the time grid and simulated investment paths.
    """

    config.validate()

    time_steps = int(round(config.years * config.steps_per_year))
    dt = config.years / time_steps

    random_generator = np.random.default_rng(config.seed)

    random_shocks = random_generator.standard_normal(
        size=(time_steps, config.simulations)
    )

    drift = (
        config.annual_return
        - 0.5 * config.annual_volatility**2
    ) * dt

    diffusion = (
        config.annual_volatility
        * np.sqrt(dt)
        * random_shocks
    )

    log_returns = drift + diffusion
    cumulative_returns = np.cumsum(log_returns, axis=0)

    paths = config.initial_value * np.exp(cumulative_returns)

    initial_row = np.full(
        shape=(1, config.simulations),
        fill_value=config.initial_value,
    )

    paths = np.vstack((initial_row, paths))

    time_grid = np.linspace(
        start=0.0,
        stop=config.years,
        num=time_steps + 1,
    )

    return time_grid, paths


if __name__ == "__main__":
    # Imported only when running this module directly. This keeps the
    # mathematical model independent from visualization dependencies.
    from src.visualization import create_all_visualizations

    configuration = SimulationConfig()

    time, simulated_paths = simulate_gbm(configuration)
    terminal_values = simulated_paths[-1]

    metrics = calculate_risk_metrics(
        terminal_values=terminal_values,
        initial_value=configuration.initial_value,
    )

    print("\nMonte Carlo simulation")
    print(f"Number of simulations: {configuration.simulations:,}")
    print(f"Initial investment: ${configuration.initial_value:,.2f}")
    print(f"Average final value: ${metrics.expected_final_value:,.2f}")
    print(f"Median final value: ${metrics.percentile_50:,.2f}")
    print(f"Minimum final value: ${terminal_values.min():,.2f}")
    print(f"Maximum final value: ${terminal_values.max():,.2f}")

    print("\nRisk analysis")
    print(f"Expected profit: ${metrics.expected_profit:,.2f}")
    print(f"Probability of loss: {metrics.probability_of_loss:.2%}")
    print(f"Value at Risk (95%): ${metrics.value_at_risk:,.2f}")
    print(
        f"Conditional Value at Risk (95%): "
        f"${metrics.conditional_value_at_risk:,.2f}"
    )
    print(f"5th percentile: ${metrics.percentile_5:,.2f}")
    print(f"50th percentile: ${metrics.percentile_50:,.2f}")
    print(f"95th percentile: ${metrics.percentile_95:,.2f}")

    generated_figures = create_all_visualizations(
        time_grid=time,
        paths=simulated_paths,
        initial_value=configuration.initial_value,
    )

    print("\nGenerated figures")
    for figure_path in generated_figures:
        print(f"- {figure_path}")
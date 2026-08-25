"""Monte Carlo simulation using Geometric Brownian Motion."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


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
    configuration = SimulationConfig()

    time, simulated_paths = simulate_gbm(configuration)

    terminal_values = simulated_paths[-1]

    print(f"Number of simulations: {configuration.simulations:,}")
    print(f"Initial investment: ${configuration.initial_value:,.2f}")
    print(f"Average final value: ${terminal_values.mean():,.2f}")
    print(f"Median final value: ${np.median(terminal_values):,.2f}")
    print(f"Minimum final value: ${terminal_values.min():,.2f}")
    print(f"Maximum final value: ${terminal_values.max():,.2f}")
"""Visualizations for Monte Carlo simulation results."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from numpy.typing import NDArray


FIGURES_DIRECTORY = Path("results/figures")


def configure_style() -> None:
    """Configure the visual style used by all charts."""

    sns.set_theme(style="whitegrid", context="talk")


def plot_simulation_paths(
    time_grid: NDArray[np.float64],
    paths: NDArray[np.float64],
    paths_to_show: int = 100,
) -> Path:
    """Create a chart containing a sample of simulated paths."""

    configure_style()
    FIGURES_DIRECTORY.mkdir(parents=True, exist_ok=True)

    number_of_paths = min(paths_to_show, paths.shape[1])

    figure, axis = plt.subplots(figsize=(14, 8))

    axis.plot(
        time_grid,
        paths[:, :number_of_paths],
        linewidth=0.8,
        alpha=0.30,
    )

    axis.set_title("Monte Carlo Investment Paths")
    axis.set_xlabel("Time (years)")
    axis.set_ylabel("Investment value ($)")

    figure.tight_layout()

    output_path = FIGURES_DIRECTORY / "simulation_paths.png"
    figure.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(figure)

    return output_path


def plot_terminal_distribution(
    terminal_values: NDArray[np.float64],
    initial_value: float,
) -> Path:
    """Create a histogram of the simulated terminal values."""

    configure_style()
    FIGURES_DIRECTORY.mkdir(parents=True, exist_ok=True)

    average_value = float(terminal_values.mean())
    percentile_5 = float(np.percentile(terminal_values, 5))
    percentile_95 = float(np.percentile(terminal_values, 95))

    figure, axis = plt.subplots(figsize=(14, 8))

    sns.histplot(
        terminal_values,
        bins=60,
        kde=True,
        color="#386CB0",
        alpha=0.70,
        ax=axis,
    )

    axis.axvline(
        initial_value,
        color="#D62728",
        linestyle="--",
        linewidth=2,
        label=f"Initial investment: ${initial_value:,.0f}",
    )

    axis.axvline(
        average_value,
        color="#2CA02C",
        linestyle="-",
        linewidth=2,
        label=f"Average final value: ${average_value:,.0f}",
    )

    axis.axvline(
        percentile_5,
        color="#FF7F0E",
        linestyle=":",
        linewidth=2,
        label=f"5th percentile: ${percentile_5:,.0f}",
    )

    axis.axvline(
        percentile_95,
        color="#9467BD",
        linestyle=":",
        linewidth=2,
        label=f"95th percentile: ${percentile_95:,.0f}",
    )

    axis.set_title("Distribution of Final Investment Values")
    axis.set_xlabel("Final investment value ($)")
    axis.set_ylabel("Frequency")
    axis.legend()

    figure.tight_layout()

    output_path = FIGURES_DIRECTORY / "terminal_distribution.png"
    figure.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(figure)

    return output_path


def plot_percentile_bands(
    time_grid: NDArray[np.float64],
    paths: NDArray[np.float64],
) -> Path:
    """Create a chart with median and percentile bands."""

    configure_style()
    FIGURES_DIRECTORY.mkdir(parents=True, exist_ok=True)

    percentile_5 = np.percentile(paths, 5, axis=1)
    percentile_25 = np.percentile(paths, 25, axis=1)
    percentile_50 = np.percentile(paths, 50, axis=1)
    percentile_75 = np.percentile(paths, 75, axis=1)
    percentile_95 = np.percentile(paths, 95, axis=1)

    figure, axis = plt.subplots(figsize=(14, 8))

    axis.fill_between(
        time_grid,
        percentile_5,
        percentile_95,
        color="#9ECAE1",
        alpha=0.45,
        label="5th–95th percentile",
    )

    axis.fill_between(
        time_grid,
        percentile_25,
        percentile_75,
        color="#3182BD",
        alpha=0.35,
        label="25th–75th percentile",
    )

    axis.plot(
        time_grid,
        percentile_50,
        color="#08306B",
        linewidth=2.5,
        label="Median",
    )

    axis.set_title("Probabilistic Investment Growth")
    axis.set_xlabel("Time (years)")
    axis.set_ylabel("Investment value ($)")
    axis.legend()

    figure.tight_layout()

    output_path = FIGURES_DIRECTORY / "percentile_bands.png"
    figure.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(figure)

    return output_path


def create_all_visualizations(
    time_grid: NDArray[np.float64],
    paths: NDArray[np.float64],
    initial_value: float,
) -> list[Path]:
    """Create and save every visualization."""

    terminal_values = paths[-1]

    return [
        plot_simulation_paths(time_grid, paths),
        plot_terminal_distribution(terminal_values, initial_value),
        plot_percentile_bands(time_grid, paths),
    ]
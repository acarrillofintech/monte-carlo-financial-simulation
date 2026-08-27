"""Tests for the Monte Carlo simulation module."""

import numpy as np
import pytest

from src.simulation import SimulationConfig, simulate_gbm


def test_simulation_returns_expected_dimensions() -> None:
    """The time grid and paths should have the expected dimensions."""

    config = SimulationConfig(
        years=2,
        simulations=100,
        steps_per_year=12,
        seed=42,
    )

    time_grid, paths = simulate_gbm(config)

    expected_steps = 2 * 12

    assert time_grid.shape == (expected_steps + 1,)
    assert paths.shape == (expected_steps + 1, 100)


def test_all_paths_start_at_initial_value() -> None:
    """Every simulated path should start at the initial investment."""

    config = SimulationConfig(
        initial_value=5_000.0,
        simulations=50,
        seed=42,
    )

    _, paths = simulate_gbm(config)

    assert np.all(paths[0] == config.initial_value)


def test_simulated_values_are_positive() -> None:
    """Geometric Brownian Motion should produce positive values."""

    config = SimulationConfig(
        simulations=100,
        seed=42,
    )

    _, paths = simulate_gbm(config)

    assert np.all(paths > 0)


def test_simulation_is_reproducible_with_same_seed() -> None:
    """The same seed should generate identical simulations."""

    config = SimulationConfig(
        simulations=100,
        steps_per_year=12,
        seed=42,
    )

    first_time_grid, first_paths = simulate_gbm(config)
    second_time_grid, second_paths = simulate_gbm(config)

    np.testing.assert_array_equal(first_time_grid, second_time_grid)
    np.testing.assert_array_equal(first_paths, second_paths)


def test_different_seeds_produce_different_paths() -> None:
    """Different seeds should generate different simulations."""

    first_config = SimulationConfig(
        simulations=100,
        steps_per_year=12,
        seed=42,
    )

    second_config = SimulationConfig(
        simulations=100,
        steps_per_year=12,
        seed=100,
    )

    _, first_paths = simulate_gbm(first_config)
    _, second_paths = simulate_gbm(second_config)

    assert not np.array_equal(first_paths, second_paths)


@pytest.mark.parametrize(
    ("field_name", "invalid_value"),
    [
        ("initial_value", 0.0),
        ("initial_value", -1_000.0),
        ("annual_volatility", -0.01),
        ("years", 0.0),
        ("years", -1.0),
        ("simulations", 0),
        ("simulations", -100),
        ("steps_per_year", 0),
        ("steps_per_year", -12),
    ],
)
def test_invalid_configuration_raises_value_error(
    field_name: str,
    invalid_value: float | int,
) -> None:
    """Invalid simulation parameters should raise ValueError."""

    configuration_values = {
        "initial_value": 10_000.0,
        "annual_return": 0.08,
        "annual_volatility": 0.20,
        "years": 1.0,
        "simulations": 100,
        "steps_per_year": 12,
        "seed": 42,
    }

    configuration_values[field_name] = invalid_value
    config = SimulationConfig(**configuration_values)

    with pytest.raises(ValueError):
        simulate_gbm(config)
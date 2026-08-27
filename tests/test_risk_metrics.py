"""Tests for the financial risk metrics module."""

import numpy as np
import pytest

from src.risk_metrics import calculate_risk_metrics


def test_calculate_risk_metrics_with_known_values() -> None:
    """Risk metrics should match manually calculated results."""

    terminal_values = np.array(
        [8_000.0, 9_000.0, 10_000.0, 11_000.0, 12_000.0]
    )

    metrics = calculate_risk_metrics(
        terminal_values=terminal_values,
        initial_value=10_000.0,
    )

    assert metrics.expected_final_value == pytest.approx(10_000.0)
    assert metrics.expected_profit == pytest.approx(0.0)
    assert metrics.probability_of_loss == pytest.approx(0.40)

    assert metrics.percentile_5 == pytest.approx(8_200.0)
    assert metrics.percentile_50 == pytest.approx(10_000.0)
    assert metrics.percentile_95 == pytest.approx(11_800.0)

    assert metrics.value_at_risk == pytest.approx(1_800.0)
    assert metrics.conditional_value_at_risk == pytest.approx(2_000.0)


def test_no_loss_scenario_returns_zero_probability() -> None:
    """The probability of loss should be zero when all values are higher."""

    terminal_values = np.array(
        [10_000.0, 10_500.0, 11_000.0, 12_000.0]
    )

    metrics = calculate_risk_metrics(
        terminal_values=terminal_values,
        initial_value=10_000.0,
    )

    assert metrics.probability_of_loss == pytest.approx(0.0)
    assert metrics.expected_profit > 0


def test_all_loss_scenario_returns_full_probability() -> None:
    """The probability of loss should be one when all values are lower."""

    terminal_values = np.array(
        [6_000.0, 7_000.0, 8_000.0, 9_000.0]
    )

    metrics = calculate_risk_metrics(
        terminal_values=terminal_values,
        initial_value=10_000.0,
    )

    assert metrics.probability_of_loss == pytest.approx(1.0)
    assert metrics.expected_profit < 0


def test_metrics_are_returned_as_floats() -> None:
    """Every metric should be returned as a Python float."""

    terminal_values = np.array(
        [8_000.0, 10_000.0, 12_000.0]
    )

    metrics = calculate_risk_metrics(
        terminal_values=terminal_values,
        initial_value=10_000.0,
    )

    assert isinstance(metrics.expected_final_value, float)
    assert isinstance(metrics.expected_profit, float)
    assert isinstance(metrics.probability_of_loss, float)
    assert isinstance(metrics.value_at_risk, float)
    assert isinstance(metrics.conditional_value_at_risk, float)
    assert isinstance(metrics.percentile_5, float)
    assert isinstance(metrics.percentile_50, float)
    assert isinstance(metrics.percentile_95, float)
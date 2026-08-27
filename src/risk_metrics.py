"""Risk metrics for Monte Carlo simulation results."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class RiskMetrics:
    """Summary of investment risk and expected performance."""

    expected_final_value: float
    expected_profit: float
    probability_of_loss: float
    value_at_risk: float
    conditional_value_at_risk: float
    percentile_5: float
    percentile_50: float
    percentile_95: float


def calculate_risk_metrics(
    terminal_values: NDArray[np.float64],
    initial_value: float,
    confidence_level: float = 0.95,
) -> RiskMetrics:
    """Calculate performance and downside-risk metrics."""

    if terminal_values.size == 0:
        raise ValueError("Terminal values cannot be empty.")

    if initial_value <= 0:
        raise ValueError("Initial value must be greater than zero.")

    if not 0 < confidence_level < 1:
        raise ValueError("Confidence level must be between zero and one.")

    losses = initial_value - terminal_values
    value_at_risk = float(np.quantile(losses, confidence_level))

    tail_losses = losses[losses >= value_at_risk]
    conditional_value_at_risk = float(tail_losses.mean())

    return RiskMetrics(
        expected_final_value=float(terminal_values.mean()),
        expected_profit=float(terminal_values.mean() - initial_value),
        probability_of_loss=float(
            np.mean(terminal_values < initial_value)
        ),
        value_at_risk=value_at_risk,
        conditional_value_at_risk=conditional_value_at_risk,
        percentile_5=float(np.percentile(terminal_values, 5)),
        percentile_50=float(np.percentile(terminal_values, 50)),
        percentile_95=float(np.percentile(terminal_values, 95)),
    )
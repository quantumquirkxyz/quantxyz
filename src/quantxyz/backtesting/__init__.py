"""Research-only cost-aware backtesting interfaces."""

from .costs import BacktestResult, cost_aware_returns, net_return, transaction_cost

__all__ = ["BacktestResult", "cost_aware_returns", "net_return", "transaction_cost"]

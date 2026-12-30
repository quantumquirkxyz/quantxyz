"""Research-only event-driven backtesting interfaces."""

from .costs import BacktestResult, cost_aware_returns, net_return, transaction_cost
from .engine import EventBacktestEngine, EventBacktestResult
from .fills import MarketEvent, SimulatedFill, simulate_fill
from .kill_switch import KillSwitch
from .ledger import EventLedger, Fill, LedgerReconciliation, LedgerSummary, Order
from .orders import ResearchOrder
from .positions import PositionSnapshot, PositionState
from .walk_forward import WalkForwardWindow, collect_walk_forward_scores, walk_forward_windows

__all__ = [
    "BacktestResult",
    "EventBacktestEngine",
    "EventBacktestResult",
    "EventLedger",
    "Fill",
    "KillSwitch",
    "LedgerReconciliation",
    "LedgerSummary",
    "MarketEvent",
    "Order",
    "PositionSnapshot",
    "PositionState",
    "ResearchOrder",
    "SimulatedFill",
    "WalkForwardWindow",
    "collect_walk_forward_scores",
    "cost_aware_returns",
    "net_return",
    "simulate_fill",
    "transaction_cost",
    "walk_forward_windows",
]

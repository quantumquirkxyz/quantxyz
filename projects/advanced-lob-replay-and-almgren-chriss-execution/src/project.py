import numpy as np

from quantxyz.backtesting.costs import transaction_cost


def sliced_cost(notional, spread_bps=2.0):
    return float(transaction_cost(np.asarray(notional), spread_bps=spread_bps).sum())

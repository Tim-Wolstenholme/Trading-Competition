from submission import Trader
import pandas as pd
import numpy as np
from datamodel import *


class StrategyEvaluator:
    def __init__(self):
        # Strat is Trader
        self.trader_data = {}
        self.analytics = {}
        self.strat = Trader()
        self.position = {}
        self.pnl = 0

    def data_importer(self):
        # Get L2 market data for a specific day
        df = pd.DataFrame()
        return df

    def strategy_importer(self):
        # Import strategy from folder
        ...

    def update_analytics(self):
        #Update stuff for Backtest graphs
        ...

    def order_match(self, orders):
        # Thinking of doing something like an acceptance probability in mcmc for if a trade gets matched, i.e.
        # p = min{1,some ratio looking at distance from fair}
        matched_orders: list[Order] = []
        return matched_orders

    def final_clear(self, final_prices):
        ...

    def run_strat(self):
        df = self.data_importer()
        for index, row in df.iterrows():
            buy_orders = {}
            sell_orders = {}
            if row["bid1"]:
                sell_orders[row["bid1"]] = row["bid1Volume"]
                if row["bid2"]:
                    sell_orders[row["bid2"]] = row["bid2Volume"]
                    if row["bid3"]:
                        sell_orders[row["bid3"]] = row["bid3Volume"]
            if row["offer1"]:
                buy_orders[row["offer1"]] = row["offer1Volume"]
                if row["offer2"]:
                    buy_orders[row["offer2"]] = row["offer2Volume"]
                    if row["offer3"]:
                        buy_orders[row["offer3"]] = row["offer3Volume"]
            state = TradingState(self.trader_data, index, buy_orders, sell_orders, self.position)
            orders, self.trader_data = self.strat.run(state)
            matched = self.order_match(orders)
            for order in matched:
                self.position[order.symbol] += order.volume
                self.pnl -= order.volume * order.price

        # At end fill all orders  - we need to just clear no matter what, so assume inf volume for bid/ask 3
        # Also unsure of these indices here, depends on how we index df
        final_prices = {}
        self.final_clear(final_prices)
        return self.pnl, self.analytics

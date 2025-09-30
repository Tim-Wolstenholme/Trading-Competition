from submission import Trader
import pandas as pd
import numpy as np
from datamodel import *
PRODUCTS = []
TIMESTAMPS = list(range(1,10001))
class TimestampPrices:
    def __init__(self,df,timestamp):
        #Contains a dictionary which holds every price, and then dictionary of bids and offers
        self.prices = {}
        for product in PRODUCTS:
            row = df.loc[(timestamp,product)]
            price_dict = row[["bid1","bid1vol","bid2","bid2vol","bid3","bid3vol","mid",
                              "ask1","ask1vol","ask2","ask2vol","ask3","ask3vol"]].to_dict()
            self.prices[product] = price_dict
        self.timestamp = timestamp

class StrategyEvaluator:
    def __init__(self):
        # Strat is Trader object
        self.trader_data = {}
        self.analytics = {"pnl":[],"position":{}}
        self.strat = Trader()
        self.position = {}
        self.pnl = 0

    def data_importer(self):
        # Get L2 market data for a specific day
        df = pd.DataFrame(index=["timestamp","product"])
        return df

    def strategy_importer(self):
        # Import strategy from folder
        ...

    def update_analytics(self):
        #Update stuff for Backtest graphs
        self.analytics["pnl"].append(self.pnl)
        for product in PRODUCTS:
            self.analytics["position"][product] = self.position[product]

    def order_match(self, orders):
        # Thinking of doing something like an acceptance probability in mcmc for if a trade gets matched, i.e.
        # p = min{1,some ratio looking at distance from fair}
        #May also have to look into momentum and liquidity to factor into this and how tight spreads are
        matched_orders: list[Order] = []
        return matched_orders

    def run_strat(self):
        df = self.data_importer()
        for timestamp in TIMESTAMPS:
            data = TimestampPrices(df,timestamp)
            buy_orders = {}
            sell_orders = {}
            for product in PRODUCTS:
                if data.prices[product]["bid1"]:
                    sell_orders[product][data.prices[product]["bid1"]] = data.prices[product]["bid1vol"]
                    if data.prices[product]["bid2"]:
                        sell_orders[product][data.prices[product]["bid2"]] = data.prices[product]["bid2Volume"]
                        if data.prices[product]["bid3"]:
                            sell_orders[product][data.prices[product]["bid3"]] = data.prices[product]["bid3Volume"]
                if data.prices[product]["offer1"]:
                    buy_orders[product][data.prices[product]["offer1"]] = data.prices[product]["offer1Volume"]
                    if data.prices[product]["offer2"]:
                        buy_orders[product][data.prices[product]["offer2"]] = data.prices[product]["offer2Volume"]
                        if row["offer3"]:
                            buy_orders[product][data.prices[product]["offer3"]] = data.prices[product]["offer3Volume"]
            state = TradingState(self.trader_data, index, buy_orders, sell_orders, self.position)
            orders, self.trader_data = self.strat.run(state)
            matched = self.order_match(orders)
            for order in matched:
                self.position[order.symbol] += order.volume
                self.pnl -= order.volume * order.price
            update_analytics()
        final_prices = {}
        for product in PRODUCTS:
            final_prices[product] = df.loc[(10000,product),"mid_price"]
        for product, pos in self.position.items():
            self.pnl += pos * final_prices[product]

        return self.pnl, self.analytics

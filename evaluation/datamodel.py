#File to set up all the classes which model all the data in the competition
import numpy as np

class Trade:
    def __init(self, symbol, price, quantity, timestamp):
        self.symbol = symbol
        self.price = price
        self.quantity = quantity
        self.timestamp = timestamp

    def __str__(self):
        return str(self.quantity) + " " + self.symbol + " sold at " + str(self.price) + " on " + str(self.timestamp)

class Order:
    def __init__(self, symbol, price, quantity):
        self.symbol = symbol
        self.price = price
        self.volume = volume

class TradingState(object):

    def __init__(self,traderData,timestamp,buy_orders,sell_orders,position):
        self.traderData = traderData
        self.timestamp = timestamp
        self.position = position
        self.buy_orders = buy_orders
        self.sell_orders = sell_orders

class RFQ:
    def __init__(self, product):
        self.product = product

    #Added inherent randomness within the distribution by using np random
    def accept(self, quoted,prices,side):
        if side == "BUY":
            quoted_price = quoted[1]
        else:
            quoted_price = quoted[0]
        pct_diff = abs(quoted_price - prices[self.product])
        std_dev_factor = 1+np.random.random()
        alpha = 1/(1+(std_dev_factor*pct_diff)**2.5)
        prob = min(alpha,1)
        if np.random.random() < prob:
            return True
        return False




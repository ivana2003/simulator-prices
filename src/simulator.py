import numpy as np
import random

class Asset:
    def __init__(self):
        self.starting_price = 100
        self.volatility = 0.01
        self.drift = 0.0003
        self.days = 200

    def simulate_returns(self):
        returns = np.random.normal(self.drift, self.volatility, self.days)
        return returns
    

    def simulate_prices(self):
        price = self.starting_price
        prices = [price]
        returns = self.simulate_returns()
        for i in range(self.days):
            price = price *(1+returns[i])
            prices.append(price) 
        return prices
            





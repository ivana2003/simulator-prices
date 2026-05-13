#%%
from simulator import Asset

    
    
a = Asset()
print(a.starting_price)
returns = a.simulate_returns()
print(returns)
prices = a.simulate_prices()
print(prices)

# %%

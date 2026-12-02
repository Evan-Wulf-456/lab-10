'''Task 2: Group and Aggregate Trades
Implement task2_group_trades(trades_df).
Part A: Group by Stock
1.	Group trades by stock symbol using groupby().
2.	Calculate the total quantity using sum().
3.	Calculate the average quantity using mean().
4.	Count the number of trades using count().
Part B: Group by Purchase Date
1.	Group trades by purchase date.
2.	Calculate the total quantity traded on each date.
3.	Count the number of trades on each date.
4.	Calculate the average quantity per trade.
'''
def task2_group_trades(trades_df):
    
    stock_grouped = trades_df.groupby('stock')
    stock_summary = stock_grouped.agg(
        total_quantity=('quantity', 'sum'),
        average_quantity=('quantity', 'mean'),
        trade_count=('quantity', 'count')
    )

    
    date_grouped = trades_df.groupby('date')
    date_summary = date_grouped.agg(
        total_quantity=('quantity', 'sum'),
        trade_count=('quantity', 'count'),
        average_quantity=('quantity', 'mean')
    )

    return stock_summary, date_summary



'''Task 3: Group and Aggregate Stock Prices
Implement task3_group_prices(prices_df).
1.	Group prices by stock symbol.
2.	Calculate the average price for each stock.
3.	Find the minimum and maximum price for each stock.
4.	Use agg() to calculate multiple statistics in one operation.'''

def task3_group_prices(prices_df):
    stock_grouped = prices_df.groupby('stock')
    stock_summary = stock_grouped.agg(
        average_price=('price', 'mean'),
        min_price=('price', 'min'),
        max_price=('price', 'max')
    )

    return stock_summary

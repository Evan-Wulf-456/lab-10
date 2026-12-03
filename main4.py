import pandas as pd

def task1_load_explore(): 

    # Load Prices and Trades Datasets into separate DataFrames

    prices_df = pd.read_csv('Data/prices.csv')
    trades_df = pd.read_csv('Data/trades.csv')

    # Display the First Five Rows of each DataFrame

    first_five_prices = prices_df.head()
    print("\nFirst Five Price DataFrame Rows:")
    print()
    print(first_five_prices)

    first_five_trades = trades_df.head()
    print("\nFirst Five Trades DataFrame Rows:")
    print()
    print(first_five_trades)

    # Display Dimensions, Column, Data Types

    prices_dimensions = prices_df.shape
    print("\nPrices Dataset Dimensions:")
    print()
    print(prices_dimensions)

    prices_column_name = prices_df.columns
    print("\nPrices Column Names:")
    print()
    print(prices_column_name)

    prices_data_type = prices_df.dtypes
    print("\nPrices Data Type:")
    print()
    print(prices_data_type)

    trades_dimensions = trades_df.shape
    print("\nTrades Dataset Dimensions:")
    print()
    print(trades_dimensions)

    trades_column_names = trades_df.columns
    print("\nTrades Column Names:")
    print()
    print(trades_column_names)

    trades_data_type = trades_df.dtypes
    print("\nTrades Data Type:")
    print()
    print(trades_data_type)

    # Check for Missing Values

    missing_values_prices = prices_df.isna().sum()
    print("\nMissing Prices Dataset Values:")
    print()
    print(missing_values_prices)

    missing_values_trades = trades_df.isna().sum()
    print("\nMissing Trades Dataset Values:")
    print()
    print(missing_values_trades)

    # Identify the Columns Needed for the Grouping Tasks

    print(
    "\nThe columns needed for grouping are:\n"
    "- prices_df: stock and price\n"
    "- trades_df: stock, purchase_date, and qty\n"
    )

    # Return the Prices and Trades DataFrames
    return prices_df, trades_df


def task2_group_trades(trades_df):
    
    """ PART A """

    # Group Trades by Stock Symbol using groupby()
    group_trades_stock = trades_df.groupby("stock")

    # Calculate the Total Quantity using sum() on Each Stock
    calculate_total_qty_sum_stock = group_trades_stock["qty"].sum()
    print("\nTotal Quantity for Each Stock:\n")
    print(calculate_total_qty_sum_stock)

    # Calculate the Average Quantity using mean() on Each Stock
    calculate_avg_trade_quantity_stock = group_trades_stock["qty"].mean()
    print("\nAverage Trade Quantity for Each Stock:\n")
    print(calculate_avg_trade_quantity_stock)

    # Count the Number of Trades using count() on Each Stock
    calculate_number_of_trades_stock = group_trades_stock["trade_id"].count()
    print("\nNumber of Trades in Each Stock:\n")
    print(calculate_number_of_trades_stock)

    """ PART B """

    # Group Trades by Purchase Date using groupby()
    group_trades_purchase_date = trades_df.groupby("purchase_date")

    # Calculate the Total Quantity using sum() on Each Date
    calculate_total_quantity_purchase_date = group_trades_purchase_date["qty"].sum()
    print("\nTotal Quantity for Each Purchase Date:\n")
    print(calculate_total_quantity_purchase_date)

    # Count the Number of Trades using count() on Each Date
    calculate_number_of_trades_purchase_date = group_trades_purchase_date["trade_id"].count()
    print("\nNumber of Trades in Each Purchase Date:\n")
    print(calculate_number_of_trades_purchase_date)

    # Calculate the Average Quantity per Trade for Each Purchase Date
    calculate_avg_trade_quantity_purchase_date = group_trades_purchase_date["qty"].mean()
    print("\nAverage Trade Quantity in Each Purchase Date:\n")
    print(calculate_avg_trade_quantity_purchase_date)

    return trades_df, group_trades_stock, calculate_total_qty_sum_stock, calculate_avg_trade_quantity_stock, calculate_number_of_trades_stock, group_trades_purchase_date, calculate_total_quantity_purchase_date, calculate_number_of_trades_purchase_date, calculate_avg_trade_quantity_purchase_date


def task3_group_prices(prices_df):

    # Group Prices by Stock Symbol 
    group_prices_stock = prices_df.groupby("stock")

    # Calculate the Average Price for Each Stock using mean()
    calculate_avg_price_stock = group_prices_stock["price"].mean()
    print("\nAverage Price for Each Stock:\n")
    print(calculate_avg_price_stock)

    # Find the Minimum and Maximum Price for Each Stock 
    calculate_min_stock_price = group_prices_stock["price"].min()
    print("\nMinimum Price for Each Stock:\n")
    print(calculate_min_stock_price)

    calculate_max_stock_price = group_prices_stock["price"].max()
    print("\nMaximum Price for Each Stock:\n")
    print(calculate_max_stock_price)

    # Calculate Summary Statistics using the agg() function
    summary_price_statistics = group_prices_stock.agg({"price": ["mean", "median",
                                                                "min", "max", "std"]})
    print("\nPrice Statistics:\n")
    print(summary_price_statistics)

    # Calculate Widest Price Range
    widest_price_range = calculate_max_stock_price - calculate_min_stock_price
    print("\nWidest Price Range:\n")
    print(widest_price_range)

    stock_with_widest_range = widest_price_range.idxmax()
    largest_range = widest_price_range.max()

    print("\nStock with the Widest Price Range:")
    print(stock_with_widest_range)

    print("Largest Price Range:")
    print(largest_range)
    
    return group_prices_stock, calculate_avg_price_stock, calculate_min_stock_price, calculate_max_stock_price, summary_price_statistics, widest_price_range, stock_with_widest_range, largest_range


def task4_group_multiple_columns(trades_df):

    # Group Trades by Stock Symbol and Purchase Date
    group_trades = trades_df.groupby(["stock", "purchase_date"])

    # Calculate the Total Quantity for Each Stock on Each Date
    calculate_total_quantity = group_trades["qty"].sum()
    print("\nTotal Quantity for Each Stock on Each Date:\n")
    print(calculate_total_quantity)

    # Count the Number of Trades in Each Group
    calculate_num_trades = group_trades["trade_id"].count()
    print("\nNumber of Trades in Each Group:\n")
    print(calculate_num_trades)

    # Calculate the Average Trade Quantity for Each Group 
    calculate_avg_trade_quantity = group_trades["qty"].mean()
    print("\nAverage Trade Quantity for Each Group:\n")
    print(calculate_avg_trade_quantity)

    return group_trades, calculate_total_quantity, calculate_num_trades, calculate_avg_trade_quantity
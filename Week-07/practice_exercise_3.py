# Bean & Brew - Week 7, Module 2
import pandas as pd
import numpy as np
print('pandas is ready!')


# Task 1.1: Drink prices as a Series
print("---List without given Index names---")
price_list = [4.75, 4.25, 5.25]
prices = pd.Series(price_list)
print(prices)
print()
#This part replaces the index with index names and displays
print("---List with Index Names---")
prices = pd.Series(price_list, index=['Latte', 'Cold Brew', 'Mocha'])
print(prices)
print()
#This one displays the dictionary which already has index names and values
print("---List using only a Dictionary for index and values---")
menu_dict = {'Chai': 4.50, 'Espresso': 3.00}
more_prices = pd.Series(menu_dict)
print(more_prices)
print()
#Printing the price of a specific column from the prices list, which in this case is 'mocha'
print("---Displaying only Mocha Prices---")
print(prices['Mocha'])
print()


# Task 1.2: Build the stock DataFrame
print("---Displays the created Dictionary list with no Index Name")
stock_data = {
    'drink': ['Latte', 'Cold Brew', 'Mocha'],
    'cups_left': [120, 54, 98]
}
stock = pd.DataFrame(stock_data)
print(stock)
print()
print(stock.to_string())
print()
print("---Same principle of making a DataFrame with no Index Name")
arr = np.array([[120, 54, 98]])
print(pd.DataFrame(arr))
print()


# Task 1.3: Insert a column and build sample data
print("---This inserts the column name 'size' in index 1 of column with the values [M,L,M]")
stock.insert(1, 'size', ['M', 'L', 'M'])
print(stock)
print()
print("---Quick way to fill a test table---")
sample = pd.DataFrame(np.arange(6).reshape((3, 2)),
index=['Back Bay', 'Kendall', 'Seaport'],
columns=['Mon', 'Tue'])
print(sample)
print()


# Task 1.4: Rows by label and by position
# Creates the DataFrame with a dictionary with column names and column values
print("---This is a standard Dictionary with Index Names---")
cups = pd.DataFrame({
    'Mon': [120, 98, 143], 
    'Tue': [135, 110, 128]},
index=['Back Bay', 'Kendall', 'Seaport']) # This changes the Indexes of the rows to these names
print(cups)
print()
print("---Displays only the values of everything AFTER the 'Kendall' row---")
print(cups['Kendall':])
print()
print("---Displays only the values of the 'Seaport' row---")
print(cups.loc['Seaport'])
print()
print(cups.loc[['Back Bay', 'Seaport']])
print(cups.iloc[0])
# print(cups.loc[0]) # broken: 0 is not a row label
cups.loc['Fenway'] = [88, 91] # add a new store row
print(cups)
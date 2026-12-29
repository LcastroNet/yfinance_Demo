import csv 
import sys
import matplotlib.dates as mdates
import matplotlib.units as munits
import matplotlib.pyplot as plt
import numpy as np


def Get_data(file_name):
    Dates = []
    closing_price = []
    high_price = []
    low_price = []
    opening_price = []
    volume = []

    with open(file_name, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file);



#   Optional: skip the header row

        header = next(reader)

        count = 0
        for row in reader:

            #writing to list Dates
            Dates.append(row[0])
        

            #writing to list prices
            closing_price.append(row[1])

        
            #writing to list High prices
            high_price.append(row[2])


            #Writing to list Low prices
            low_price.append(row[3])

            #writing to opening prices list
            opening_price.append(row[4])


            #writing to Volume of stock list
            volume.append(row[5])


    return Dates, closing_price, high_price, low_price, opening_price,volume




Dates, closing_price, high_price, low_price, opening_price,volume = Get_data('SPY_history.csv');

#X = Dates
#Y = Closing prices
fig, ax = plt.subplots(figsize=(5.4, 2), layout='constrained')

time = np.arange(Dates, dtype='datetime64[D]');
x = np.arange(len(time));
ax.plot(time, x)
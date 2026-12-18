
#writing data to list 

import csv
import sys
import numpy as np


Dates = []
closing_price = []
high_price = []
low_price = []
opening_price = []
volume = []

with open('SPY_history.csv', mode='r', newline='', encoding='utf-8') as file:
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

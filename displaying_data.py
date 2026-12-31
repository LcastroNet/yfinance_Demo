import csv 
import sys

import matplotlib.dates as mdates
import matplotlib.units as munits

import matplotlib.pyplot as plt
import numpy as np
import re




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


def Dates_List(list):
    #Declaration of list
    year = []
    month = []
    day = []

    for x in range(len(list)):

        #Write date list value to variable (text)
        text = list[x]

        #Find symbol in the variable
        array = re.findall(r'[0-9]+', text)

        for a in array:
            #Append value to each list
            year.append(int(array[0]));
            month.append(int(array[1]));
            day.append(int(array[2]));
    
    return day, month, year




Dates, closing_price, high_price, low_price, opening_price,volume = Get_data('SPY_history.csv');






day, month, year = Dates_List(Dates)

print (len(year))
print(len(closing_price))

plt.scatter(closing_price,year, color='blue',marker='o')
plt.xlabel('closing price')
plt.ylabel('year')
plt.title('Scatter Plot Example')
plt.show()
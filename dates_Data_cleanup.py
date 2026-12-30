import re


def Dates_each(List):
    year = []
    month = []
    day = []



    for x in range(len(List)):
        array = re.findall(r'[0-9]+', list[x])

        year.append(array[0])
        month.append(array[1])
        day.append(array[2])
        print(year)
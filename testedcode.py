# -*- coding: utf-8 -*-
"""
Created on Sun Oct 10 19:38:09 2021

@author: quiro
"""

import pandas as pd
import matplotlib.pyplot as plt



def datatable(x, y):
    df = pd.read_csv('cRAsh Statistics Victoria.csv')
    date1 = x
    date2 = y
    df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
    mask = (df0 > date1) & (df0 <= date2)
    df.loc[mask]
    return df.loc[mask]

def checkstr(l):
    if all(isinstance(item, str) for item in l):
        return True
    else:
        return False
def checksint(l):
    if all(isinstance(item, int) for item in l):
        return True
    else:
        return False

def showchart(x, y):
    df = pd.read_csv('cRAsh Statistics Victoria.csv')

    date1 = x
    date2 = y

    df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
    mask = (df0 > date1) & (df0 <= date2)

    df = df.loc[mask]
    df1 = df.groupby('ALCOHOLTIME')
    df1 = df1.get_group("Yes")

    df1 = df1.groupby('ACCIDENT_TYPE').count()
    df1['NO_ACC'] = df1['OBJECTID']
    df2 = df1['NO_ACC']
    df2 = df2.reset_index()

    df2 = df2.values.tolist()
    l1 = []
    l2 = []
    for y in df2:
        l1.append(y[0])
    for y in df2:
        l2.append(y[1])
    plt.bar(l1, l2, color=(0.2, 0.4, 0.6, 0.6))
    plt.title('Accident Type Invoving Alcohol')
    plt.xticks(l1, color='black', rotation=15 , fontsize='10',
                   horizontalalignment='right')
    plt.ylabel('freq')
    plt.xlabel('accident type')
    plt.legend()
    return plt.show()

def showchart2(x, y):

    df = pd.read_csv('cRAsh Statistics Victoria.csv')

    date1 = x
    date2 = y

    df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
    mask = (df0 > date1) & (df0 <= date2)
    
    df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
    df0 = df0.loc[mask]
    df1 = df0.reset_index()
    df1 = df1.join(df['ALCOHOLTIME'])

    yesfilter = df1['ALCOHOLTIME'] == 'Yes'
    nofilter = df1['ALCOHOLTIME'] == 'No'

    df2 = df1[yesfilter]
    df3 = df1[nofilter]

    l1 = []
    l2 = []
    l3 = []

    df2 = df2.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).ALCOHOLTIME.count()
    df2 = df2.reset_index()
    df2 = df2.values.tolist()
    for y in df2:
        l1.append(y[1])

    df3 = df3.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).ALCOHOLTIME.count()
    df3 = df3.reset_index()
    df3 = df3.values.tolist()
    for y in df3:
        l2.append(y[1])
    for y in df3:
        l3.append(y[0])

    alcoholp = [x / y for x, y in zip(map(int, l1), map(int, l2))]
    alcoholp2 = [round(num, 2) for num in alcoholp]

    import matplotlib.pyplot as plt
    plt.plot(l3, alcoholp2)
    plt.title('Alcohol related accident percentage per months')
    plt.xlabel('Date')
    plt.ylabel('Alcohol related accident percentage')
    return plt.show()

def showchart3(x, y):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')

        date1 = x
        date2 = y

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)

        l1 = []
        df['NEW_DATE'] = df['ACCIDENT_DATE'] + ' ' + df['ACCIDENT_TIME']
        df1 = pd.to_datetime(df['NEW_DATE'], format='%d/%m/%Y %H.%M.%S')
        df1 = df1.loc[mask]
        df1 = df1.reset_index()
        df1 = df1.groupby(pd.Grouper(key='NEW_DATE', freq='H')).count()
        df1 = df1.reset_index()
        df2 = pd.to_datetime(df1['NEW_DATE'], format='%d/%m/%Y %H.%M.%S')
        df2 = [d.time() for d in df2]
        df2 = pd.DataFrame({'TIME': df2})
        df2 = df2.join(df1['index'])
        df2 = df2.groupby('TIME').mean()
        df2 = df2.reset_index()
        df2 = df2.values.tolist()

        for y in df2:
            l1.append(y[1])
        r1 = list(range(0, 24))

        r2 = [round(num, 2) for num in l1]
        import matplotlib.pyplot as plt
        plt.bar(r1, r2)
        plt.title('Ave no. of Accident in each hour of the day')
        plt.xlabel('Hours')
        plt.ylabel('no. of Accident')
        values= ["12 am","1 am","2 am","3 am","4 am","5 am","5 am","7 am","8 am","9 am","10 am",
                 "11 am","12 pm","1 pm","2 pm","3 pm","4 pm","5 pm","5 pm","7 pm","8 pm","9 pm","10 pm",
                 "11 pm"]
        plt.xticks(r1, values, color='black', rotation=45 , fontsize='10',
                   horizontalalignment='right')
        plt.legend()
        return plt.show()
        
def showchart4(x, y):
        df = pd.read_csv('cRAsh Statistics Victoria.csv')

        date1 = x
        date2 = y

        df0 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        mask = (df0 > date1) & (df0 <= date2)

        df11 = pd.to_datetime(df['ACCIDENT_DATE'], format='%d/%m/%Y')
        df11 = df11.loc[mask]
        df10 = df11.reset_index()
        df10 = df10.join(df['SEVERITY'])

        filter1 = df10['SEVERITY'] == 'Fatal accident'
        filter2 = df10['SEVERITY'] == 'Other injury accident'
        filter3 = df10['SEVERITY'] == 'Serious injury accident'

        df1l1 = []
        df1l2 = []
        df2l1 = []
        df2l2 = []
        df3l1 = []
        df3l2 = []

        df1 = df10[filter1]
        df2 = df10[filter2]
        df3 = df10[filter3]



        df1 = df1.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df1 = df1.reset_index()
        df1 = df1.values.tolist()
        for y in df1:
            df1l1.append(y[0])
        for y in df1:
            df1l2.append(y[1])

        df2 = df2.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df2 = df2.reset_index()
        df2 = df2.values.tolist()
        for y in df2:
            df2l1.append(y[0])
        for y in df2:
            df2l2.append(y[1])

        df3 = df3.groupby(pd.Grouper(key='ACCIDENT_DATE', freq='m')).count()
        df3 = df3.reset_index()
        df3 = df3.values.tolist()
        for y in df3:
            df3l1.append(y[0])
        for y in df3:
            df3l2.append(y[1])

        import matplotlib.pyplot as plt

        plt.scatter(df1l1, df1l2, label="Fatal accident")
        plt.scatter(df2l1, df2l2, label="Other injury accident")
        plt.scatter(df3l1, df3l2, label="Serious injury accident")
        plt.title('No of different types severity per month')
        plt.xticks(df1l1, color='black', rotation=90, fontsize='7',
                   horizontalalignment='right')
        plt.xlabel('Date')
        plt.ylabel('severity')
        plt.legend()
        return plt.show()

def checkstr(l):
    if all(isinstance(item, str) for item in l):
        return True
    else:
        return False
def checksint(l):
    if all(isinstance(item, int) for item in l):
        return True
    else:
        return False

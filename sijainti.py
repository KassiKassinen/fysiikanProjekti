import pandas as pd
import numpy as np
from math import radians, cos, sin, asin, sqrt

path2 = "data/Location.csv"
df2 = pd.read_csv(path2)

def harversine(lon1, lat1, lon2, lat2):

    # convert desimal degrees to radians
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])

    #Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1 

    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c =  2 * asin(sqrt(a))
    r = 6371 # radius of earth  in km 
    return c * r

def laske_sijaintidata(df2):

    

    df2 = df2.copy()

    df2['dist'] = np.zeros(len(df2)) #Etäisyys pisteiden välillä
    df2['time_diff'] = np.zeros(len(df2)) #Aika pisteiden välillä

    for i in range(len(df2)-1):
    #Tämä on kahden peräkkäisen pisteen  välimatka
        df2.loc[i, 'dist'] = harversine(
        df2['Longitude (°)'][i], 
        df2['Latitude (°)'][i], 
        df2['Longitude (°)'][i+1], 
        df2['Latitude (°)'][i+1])*1000
    
    #Lasketaan myös peräkkäisten pisten välinen aika
        df2.loc[i,  'time_diff'] = (
        df2['Time (s)'][i+1] -  df2['Time (s)'][i]
        )

        df2['velocity'] = df2['dist'] / df2['time_diff'].replace(0, np.nan) #Korvataan nollalla jakaminen NaN:lla

        df2['tot_dist'] = np.cumsum(df2['dist'])

    return df2
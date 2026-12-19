import numpy  as np 
import matplotlib.pyplot as plt
from scipy.signal import butter,filtfilt,find_peaks
import pandas as pd
from cycler import cycler
import colorcet as cc


path = "data/Linear Acceleration.csv"
df = pd.read_csv(path)

"""
Suodatetaan kiihtyvyysdata. Käytin tässä pelkästään z-akselin kiihtyvyysdataa, koska se kuvasi minun mielestä parhaiten askeleita.
"""

time = df['Time (s)'].to_numpy()
acc_z = df['Linear Acceleration z (m/s^2)'].to_numpy()

# näytteenottotaajuus
dt = np.median(np.diff(time))
fs = 1 / dt

# Rajataajuus 6 Hz
fc = 6  

b, a = butter(4, fc, btype='low', fs=fs)

# Suodatus
filtered_z = filtfilt(b, a, acc_z)



def suodatettu_kiihtyvyysdata(df):

    """
    Lasketaan askelmäärät suodatetusta kiihtyvyysdatasta. Funktio palauttaa askelmäärän. Funktio toimii find_peaks-funktiolla, joka etsii suodatetusta kiihtyvyysdatasta huiput. Huiput vastaavat askeleita.
    """
    
    # find_peaks-funktio etsii suodatetusta kiihtyvyysdatasta maksimipisteet, eli kun kiihtyvyys kasvaa ja sen jälkeen alkaa laskea.
    peaks, properties = find_peaks(
    filtered_z,
    distance=int(fs * 0.3), 
    prominence=0.5 
    )

    # Lasketaan tunnistetut huiput
    step_count = len(peaks)

    return step_count

def suodatettu_kiihtyvyys_kuvaaja(df):

    """
    Piirretään suodatettu kiihtyvyysdata ja tunnistetut askeleet. Funktio palauttaa kuvaajan.
    """
    # find_peaks-funktio etsii suodatetusta kiihtyvyysdatasta maksimipisteet, eli kun kiihtyvyys kasvaa ja sen jälkeen alkaa laskea.
    peaks, properties = find_peaks(
        filtered_z,
        distance=int(fs * 0.3),
        prominence=0.5
    )

    # Lasketaan tunnistetut huiput
    step_count = len(peaks)

    plt.rcParams['axes.prop_cycle'] = cycler(color=cc.glasbey)

    plt.figure(figsize=(15,6))

    plt.plot(time, filtered_z, label='Suodatettu kiihtyvyys')

    plt.plot(
        time[peaks],
        filtered_z[peaks],
        marker='o',
        linestyle='None',
        color='blue',
        markersize=3, 
        label='Tunnistetut askeleet'
    )

    plt.title(f'Askelmäärä: {step_count}')
    plt.xlabel('Aika [s]')
    plt.ylabel('Kiihtyvyys [m/s²]')


    plt.legend()
    plt.grid()

    suodatettuKuvaaja = plt.gcf() 

    return suodatettuKuvaaja
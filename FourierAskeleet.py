import numpy  as np 
import pandas as pd
import matplotlib.pyplot as plt

path = "data/Linear Acceleration.csv"
df = pd.read_csv(path)

def fourier_askeleet(df):

    time = df['Time (s)'].to_numpy()
    acc_z = df['Linear Acceleration z (m/s^2)'].to_numpy()

    """
    Lasketaan askelmäärät käyttämällä Fourier-analyysiä. Funktio palauttaa askelmäärän. Koska askelrytmivaihtelee, mittaus on jaettu viiteen osaan ja jokaiselle osalle lasketaan askelmäärä erikseen.
    """

    # Mittauksen kestot. Suodatetunn kiihtyvyysdatakuvaajan perusteella arvioin, milloin etenemisvauhti muuttui.
    osat = [
        (0, 5),
        (5, 70),
        (70, 150),
        (150, 255),
        (255, 275)
    ]

    total_steps = 0

    for alku, loppu in osat:

        # Valitaan kyseisen mittausosuuden data
        mask = (time >= alku) & (time < loppu)
        f = acc_z[mask]

        # Poistetaan signaalin keskiarvo, jotta Fourier-analyysi toimii paremmin
        f = f - np.mean(f)
        N = len(f)

        # Lasketaan fourier-muunnos ja tehospektri
        fourier =  np.fft.fft(f,N)
        psd = fourier*np.conj(fourier)/N

        # Lasketaan näytteenottotaajuus ja fourier-taajuudet
        dt_osuus = np.median(np.diff(time[mask]))
        freq = np.fft.fftfreq(N, dt_osuus)

        # Positiiviset taajuudet
        L = np.arange(1, N//2)

        # Etsitään askelrytmiä vastaava taajuus
        alue = (freq[L] >= 0.5) & (freq[L] <= 3.5)

        freqs = freq[L][alue]
        tehot = psd[L].real[alue]

        step_freq = freqs[np.argmax(tehot)]

        # Askelmäärän arvio
        duration = time[mask][-1] - time[mask][0]
        steps = step_freq * duration
        total_steps += steps

    return total_steps

def piirrä_tehospektri(df):
    time = df['Time (s)'].to_numpy()
    acc_z = df['Linear Acceleration z (m/s^2)'].to_numpy()

    # Mittauksen kestot. Suodatetunn kiihtyvyysdatakuvaajan perusteella arvioin, milloin etenemisvauhti muuttui.
    osat = [
        (0, 5),
        (5, 70),
        (70, 150),
        (150, 255),
        (255, 275)
    ]

    plt.figure(figsize=(15,6))

    for alku, loppu in osat:

        # Valitaan kyseisen mittausosuuden data
        mask = (time >= alku) & (time < loppu)
        f = acc_z[mask]

        # Poistetaan keskiarvo
        f = f - np.mean(f)
        N = len(f)

        # Lasketaan fourier-muunnos ja tehospektri
        fourier =  np.fft.fft(f,N)
        psd = fourier*np.conj(fourier)/N  


        # Lasketaan näytteenottotaajuus ja fourier-taajuudet
        dt_osuus = np.median(np.diff(time[mask]))
        freq = np.fft.fftfreq(N, dt_osuus)

        # Positiiviset taajuudet
        L = np.arange(1, N//2)

        # Etsitään askelrytmiä vastaava taajuus
        alue = (freq[L] >= 0.5) & (freq[L] <= 3.5)

        freqs = freq[L][alue]
        tehot = psd[L].real[alue]

        # Piirretään tehospektri

        plt.plot(freqs, tehot, label=f'Osuus {alku}-{loppu}s')

    plt.xlabel('Taajuus [Hz]')
    plt.ylabel('Teho')
    plt.title('Tehospektri eri mittausosuuksille')
    plt.legend()
    plt.grid()

    tehospektri = plt.gcf()
    return tehospektri


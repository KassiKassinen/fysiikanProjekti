import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from sijainti import laske_sijaintidata
from acceleration import suodatettu_kiihtyvyysdata, suodatettu_kiihtyvyys_kuvaaja
from FourierAskeleet import fourier_askeleet, piirrä_tehospektri

url = "https://raw.githubusercontent.com/KassiKassinen/fysiikanProjekti/refs/heads/main/data/Linear%20Acceleration.csv"
url2 = "https://raw.githubusercontent.com/KassiKassinen/fysiikanProjekti/refs/heads/main/data/Location.csv"

df = pd.read_csv(url)
suodatetut_askeleet = suodatettu_kiihtyvyysdata(df)
fourier_askeleet_count = fourier_askeleet(df)
kuvaaja = suodatettu_kiihtyvyys_kuvaaja(df)
tehospektri = piirrä_tehospektri(df)

df2 = pd.read_csv(url2)
df2 = laske_sijaintidata(df2)


st.title('kävelyä ja juoksua')

#Printit
st.write("Askelmäärä suodatetusta kiihtyvyysdatasta on :", suodatetut_askeleet)
st.write("Askelmäärä Fourier analyysistä on :", fourier_askeleet_count)
st.write("Keskinpopeus on  :", df2['velocity'].mean(), 'm/s' )
st.write("kokonaismatka on  :", df2['tot_dist'].max(), 'm' )
st.write("Askelpituus on  :", df2['tot_dist'].max()/fourier_askeleet_count, 'm' )



#Tehdään kartta ja piirretään siihen reitti
start_lat = df2['Latitude (°)'].mean()
start_long = df2['Longitude (°)'].mean()

map = folium.Map(
    location = [start_lat,start_long], 
    zoom_start = 14)

#Kartta
folium.PolyLine(
    df2[['Latitude (°)', 
         'Longitude (°)']], 
         color = 'blue', 
         weight = 3.5, 
         opacity = 1).add_to(map)

#Määritetään kartan koko ja piirretään kartta streamlitissä
st_map = st_folium(map, width = 900, height = 650)

# Kiihtyvyysdatan kuvaaja
st.subheader("Suodatettu kiihtyvyysdata")
st.pyplot(kuvaaja)

# Tehospektrin kuvaaja
st.subheader("Kiihtyvyysdatan tehospektri")
st.pyplot(tehospektri)
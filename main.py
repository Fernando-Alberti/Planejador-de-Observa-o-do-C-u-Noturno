## Previsão do tempo ##
import openmeteo_requests

import pandas as pd
from datetime import datetime
import requests_cache
from retry_requests import retry

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
url = "https://api.open-meteo.com/v1/forecast"

lat=float(input("Digite a latitude de sua cidade:"))
lon=float(input("Digite a longitude de sua cidade:"))
params = {
	"latitude": lat,
	"longitude": lon,
	"hourly": ["cloud_cover", "cloud_cover_low", "cloud_cover_mid", "cloud_cover_high", "visibility"],
}
responses = openmeteo.weather_api(url, params=params)

# Process first location. Add a for-loop for multiple locations or weather models
response = responses[0]
print(f"Coordinates: {response.Latitude()}°N {response.Longitude()}°E")
print(f"Elevation: {response.Elevation()} m asl")
print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

# Process hourly data. The order of variables needs to be the same as requested.
hourly = response.Hourly()
hourly_cloud_cover_low = hourly.Variables(1).ValuesAsNumpy()
hourly_cloud_cover_mid = hourly.Variables(2).ValuesAsNumpy()
hourly_cloud_cover_high = hourly.Variables(3).ValuesAsNumpy()
hourly_visibility = hourly.Variables(4).ValuesAsNumpy()

hourly_data = {"date": pd.date_range(
	start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
	end =  pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
	freq = pd.Timedelta(seconds = hourly.Interval()),
	inclusive = "left"
)}

hourly_data["cloud_cover_low"] = hourly_cloud_cover_low
hourly_data["cloud_cover_mid"] = hourly_cloud_cover_mid
hourly_data["cloud_cover_high"] = hourly_cloud_cover_high
hourly_data["visibility"] = hourly_visibility

hourly_dataframe = pd.DataFrame(data = hourly_data)
print("\nHourly data\n", hourly_dataframe)


hourly_dataframe["date"] = pd.to_datetime(hourly_dataframe["date"], utc=True)

hoje = pd.Timestamp(datetime.utcnow().date(), tz="UTC")

hourly_dataframe_hoje = hourly_dataframe[hourly_dataframe["date"].dt.date == hoje.date()]

print(hourly_dataframe_hoje)

## Fases da lua ##
from astral import moon
import pytz

# Define o fuso da cidade
tz = pytz.timezone("America/Sao_Paulo")

# Função que retorna o nome da fase da lua
def get_moon_phase_name(dt):
    dt_local = dt.astimezone(tz)
    phase = moon.phase(dt_local)
    if phase <1:
        return "Lua Nova"
    elif 1 <= phase < 7.4:
        return "Crescente"
    elif 7.4 <= phase < 14.8:
        return "Lua Cheia"
    elif 14.8 <= phase < 22.1:
        return "Minguante"
    else:
        return "Lua Nova"

# Aplica a função ao dataframe
hourly_dataframe["moon_phase_name"] = hourly_dataframe["date"].apply(get_moon_phase_name)


pd.set_option('display.max_columns', None)

columns_to_show=[ "moon_phase_name"]

from datetime import datetime

hourly_dataframe['date']=pd.to_datetime(hourly_dataframe['date'], utc=True)
today=pd.Timestamp(datetime.utcnow().date(), tz="UTC")
df_today=hourly_dataframe[hourly_dataframe['date'].dt.date==today.date()]

print(df_today[columns_to_show])

# Nascer e pôr da Lua
from astral import Observer


# Cria o observer com a latitude e longitude que você já tem
observer = Observer(latitude=lat, longitude=lon)

# Função que retorna nascer e pôr da Lua
from astral import moon
from astral import Observer
import pytz

# Cria o observer com a latitude e longitude que você já tem
observer = Observer(latitude=lat, longitude=lon)

# Função que retorna nascer e pôr da Lua
def get_moonrise_moonset(dt):
    dt_local = dt.astimezone(tz)

    # Nascer da Lua
    try:
        nascer_lua = moon.moonrise(observer, date=dt_local)
        nascer_str = nascer_lua.strftime("%H:%M") if nascer_lua else "Não nasce"
    except:
        nascer_str = "Não nasce"

    # Pôr da Lua
    try:
        por_lua = moon.moonset(observer, date=dt_local)
        por_str = por_lua.strftime("%H:%M") if por_lua else "Não se põe"
    except:
        por_str = "Não se põe"

    return nascer_str, por_str

# Exemplo de uso com um datetime do seu dataframe
exemplo_dt = hourly_dataframe["date"].iloc[0]
nascer, por = get_moonrise_moonset(exemplo_dt)
print("Nascer da Lua:", nascer)
print("Pôr da Lua:", por)

import requests
import pandas as pd
import mplfinance as mpf
import matplotlib.pyplot as plt

def obtener_datos_historicos(criptomoneda, vs_moneda, dias):
    url = f'https://api.coingecko.com/api/v3/coins/{criptomoneda}/market_chart'
    parametros = {
        'vs_currency' : vs_moneda,
        'days' : dias
    }

    respuesta = requests.get(url, params=parametros)
    datos = respuesta.json()
    precios = datos['prices']
    df = pd.DataFrame(precios, columns=['Time', 'precio'])
    df['Time'] = pd.to_datetime(df['Time'], unit = 'ms')# transformamos milisegundos a un formato de fecha actual
    df.set_index('Time', inplace=True)
    return df

df = obtener_datos_historicos('bitcoin', 'usd', 30)
print(df)

df_candlestick = df['precio'].resample('D').ohlc()
print(df_candlestick.head())

#grafico velas 
estilo = mpf.make_mpf_style(base_mpf_style='charles')
mpf.plot(
    df_candlestick,
    type='candle',
    style=estilo,
    title='Bitcoin - Velas',
    ylabel='Precio (USD)',
)

print(df.describe())#todos los datos del df
plt.figure(figsize=(14,7))
plt.plot(df.index, df['precio'], label='Precio de cierre')
plt.title('Precio de cierre de Bitcoin')
plt.xlabel('Fecha')
plt.ylabel('Precio (USD)')
plt.legend()
plt.show()

#calcular media movil de 20 dias
df['Media_movil'] = df['precio'].rolling(window=20).mean()
plt.figure(figsize=(14,7))
plt.plot(df.index, df['precio'], label='Precio de cierre')
plt.plot(df.index, df['Media_movil'], label = 'Media movil de 20 dias', color = 'orange')
plt.title('Precio de cierre de Bitcoin con media movil de 20 dias')
plt.xlabel('Fecha')
plt.ylabel('Precio (USD)')
plt.legend()
plt.show()


    

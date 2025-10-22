import yfinance as yf 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

#Definimos los parámetros

ticker= "AMZN"
fecha_inicio="2023-01-01"
fecha_final="2024-01-01"

#Descargamos datos

datos=yf.download(tickers=ticker,start=fecha_inicio,end=fecha_final, interval="1d",
                  auto_adjust=False,multi_level_index=False)

# Calculando Rendimiento simple

datos["Rendimiento_Simple"]=datos["Close"].pct_change()

#Calculando Rendimiento Logarítmico
datos["Rendimiento_Log"]=np.log(datos["Close"]/datos["Close"].shift(periods=1))


#Calculando Rendimiento Simple Acumulado

datos["Rendimiento_Simple_Acumulado"]= (1+datos["Rendimiento_Simple"]).cumprod()-1

#Calculando Rendimiento Logarítmico Acumulado

datos["Rendimiento_Logaritmico_Acumulado"]=np.exp(datos["Rendimiento_Log"].cumsum())-1

#Mostrando los primeros registros
print("Rendimientos simple acumulado y logarístmico acumulado:")
print(datos[["Rendimiento_Simple_Acumulado","Rendimiento_Logaritmico_Acumulado"]])

#Graficamos los Rendimientos simple y lograrítmico acumulado
plt.figure(figsize=(14,7))

# Gráfica RSA
plt.subplot(2,1,1)
plt.plot(datos.index,datos["Rendimiento_Simple_Acumulado"], label="Rendimiento Simple Acumulado", color="blue")
plt.xlabel("Fecha")
plt.ylabel("Rendimiento Simple Acumulado")
plt.title("Rendimiento Simple Acumulado")
plt.legend()


# Gráfica RLA
plt.subplot(2,1,2)
plt.plot(datos.index,datos["Rendimiento_Logaritmico_Acumulado"], label="Rendimiento Logarítmico Acumulado", color="green")
plt.xlabel("Fecha")
plt.ylabel("Rendimiento Logaritmico Acumulado")
plt.title("Rendimiento Logaritmico Acumulado")
plt.legend()


plt.tight_layout()
plt.show()

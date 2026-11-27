from datetime import datetime
import matplotlib.pyplot as plt
import requests

# Endpoint que pega apenas a oscilação do dolar nos últimos 30 dias
url = "https://economia.awesomeapi.com.br/json/daily/USD-BRL/30"
requisicao = requests.get(url)

if requisicao.status_code == 200:
  dados = requisicao.json()

  # O /daily/ retorna uma lista, então o .reverse() funciona para botar em ordem cronológica
  dados.reverse()

  datas = []
  valores = []

  # Processar dados 
  for item in dados:
    data = int(item["timestamp"])
    data_formatada = datetime.fromtimestamp(data).strftime("%d/%m")
    datas.append(data_formatada)

    # Pegando o valor de fechamento
    valores.append(float(item["bid"]))

  # Formatar o gráfico
  plt.figure(figsize=(10, 5))
  plt.plot(
      datas,
      valores,
      marker="o",
      color="dodgerblue",
      linestyle="-",
      linewidth=2,
  )

  plt.title("Cotação do Dólar (USD/BRL) - Últimos 30 dias", fontsize=14)
  plt.xlabel("Data", fontsize=12)
  plt.ylabel("Valor em R$", fontsize=12)
  plt.grid(True, linestyle="--", alpha=0.6)

  plt.xticks(rotation=45)
  plt.tight_layout()

  plt.show()
else:
  print("Erro ao acessar API:", requisicao.status_code)
    
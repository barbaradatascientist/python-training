import pandas as pd
import numpy as np
from scipy.stats import trim_mean
import wquantiles 

dados = {
    'Estado' : ['Alabama', 'Alasca', 'Arizona', 'Arkansas', 'Califórnia', 'Colorado', 'Connecticut', 'Delaware'],
    'População' : [4779736, 710231, 6392017, 2915918, 37253956, 5029196, 3574097, 897934],
    'Taxa de homicídios' : [5.7, 5.6, 4.7, 5.6, 4.4, 2.8, 2.4, 5.8],
    'Abreviação' : ['AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE']
}

df = pd.DataFrame(dados)

print(df)

media = df['População'].mean() #média
media_aparada = trim_mean(df['População'], 0.1) #média aparada
mediana = df['População'].median() #mediana

print(f'Média: {media} \nMédia Aparada: {media_aparada} \nMediana: {mediana}')

media_ponderada = np.average(df['Taxa de homicídios'], weights = df['População']) #media_ponderada
mediana_ponderada = wquantiles.median(df['Taxa de homicídios'], weights = df['População']) # mediana ponderada

print(f'Média Ponderada: {media_ponderada} \nMediana: {media_ponderada}')
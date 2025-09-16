'''
1.Importe a Base Aula 002 - Exemplo.xlsx
2. Encontre a Informação
	2.1 - Qual país vendeu mais(Total)?
	2.2 - Qual o melhor vendedor?
	2.3 - Qual o melhor tipo de loja?
	2.4 - Qual é o tipo de envio mais usado?
	2.5 - Qual o público que mais atendemos (Gênero)?
	2.6 - Quem fez as 3 maiores vendas?
	2.7 - Adicione uma nova coluna comissão (Total * 5%)
'''

import pandas as pd
import numpy as np

df = pd.read_excel('Base Aula 002 - Exemplo .xlsx')

#Passo 2.1
vendas_por_pais = df.groupby('País')['Total'].sum()
pais_mais_vendas = vendas_por_pais.idxmax()

#Passo 2.2
vendedores = df.groupby('Vendedor')['Quantidade'].sum()
melhor_vendedor = vendedores.idxmax()

#Passo 2.3
loja = df.groupby('Loja')['Total'].sum()
melhor_loja = loja.idxmax()

#Passo 2.4
envio = df.groupby('Tipo de Envio')['Peso'].sum()
melhor_envio = envio.idxmax()

#Passo 2.5
genero = df.groupby('Gênero')['Preco'].sum()
genero_mais_atendido = genero.idxmax()

#Passo 2.6
vendas = df.groupby('Vendedor')['Quantidade'].sum()
maiores_vendedores = vendas.nlargest(3)

#Passo 2.7
df['Comisão'] = df['Total'] * 0.05

print(f'O país com as maiores vendas foi: {pais_mais_vendas} \n'
      f'O melhor vendedor foi: {melhor_vendedor} \n'
      f'A melhor loja foi: {melhor_loja} \n'
      f'O tipo de envio mais usado: {melhor_envio} \n'
      f'Qual o publico mais atendido (Genêro): {genero_mais_atendido} \n'
      f'Quem fez as 3 maiores vendas: {maiores_vendedores} \n'
      f'Nova coluna(Comisão): \n'
      f'{df}')




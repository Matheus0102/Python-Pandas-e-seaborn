'''
1.Escreva um programa que leia, nome, idade, sexo e país de orígem.
2. Organize cada leitura como uma lista, e insira em outra lista de armazenamento.
3. Após isso, crie um data frame usando pandas com suas respectivas colunas.
4. Calcule usando pandas.
	4.1 média de idade
	4.2 moda de idade
	4.3 mediana da idade
'''

import pandas as pd
import numpy as np

nome = []
idade = []
sexo = []
pais_de_origem = []

lista = [[nome], [idade], [sexo], [pais_de_origem]]

while True:
    nome.append(input('Digite o seu nome: '))
    idade.append(int(input('Digite a sua idade: ')))
    sexo.append(input('Digite o seu sexo[M/F]: '))
    pais_de_origem.append(input('Digite o seu País de origem: '))

    dados = {'nome': nome,
             'idade': idade,
             'sexo': sexo,
             'País de origem': pais_de_origem}

    df = pd.DataFrame(dados)
    print(f'Seus dados insiridos até o momento: \n'
          f'{df}')

    menu = input('Deseja adicionar novos valores a tabela, Sim ou Não[S/N]: ').strip().upper()[0]
    if menu == 'N':
        break

print(f'Sua Tabela ficou assim: \n'
      f'{df}')

print(f'A media de idades do grupo é: {df['idade'].mean()} \n'
      f'A moda de idade é: {df['idade'].mode()} \n'
      f'A mediana da idade é: {df['idade'].median()} ')

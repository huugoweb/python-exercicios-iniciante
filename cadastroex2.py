#Instruções:
#Peça ao usuário as seguintes informações:
#Nome
#Dia, mês e ano de nascimento
#Peso em kg
#E-mail
#Com base nesses dados, calcule e exiba:
#A idade aproximada, considerando que o ano atual é 2025
#O peso em gramas
#O IMC (Índice de Massa Corporal), usando altura fixa de 1.70 metros
#Mostre todos os dados organizadamente, incluindo os resultados dos cálculos.
#Data: 24/08/2025

print ('cadastro de usuário'.upper())
print('x'*50)
nome = input('Digite seu nome: ').title()
dia = int(input('Digite seu dia de nascimento: '))
mes = int(input('Digite seu mês de nascimento: '))
ano = int(input('Digite seu ano de nascimento: '))
peso = float(input('Digite seu peso em Kg separando por ''.'' em vez de '','': '))
altura = float(input('Digite sua altura: '))
print('x'*50)
print('A idade aproximada é:', 2025-ano)
print('Seu peso em gramas é: ', peso*1000,'g')
print('Seu IMC é:', peso/(altura**2))
print('x'*50)
lista = (nome, dia, mes, ano, peso, altura)
print(lista)



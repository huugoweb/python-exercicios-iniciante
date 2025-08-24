print('sistema de cadastro'.upper())
print('x'*50)
nome = input('Digite seu nome: ').title()
dia = str(input('Digite sua dia de nascimento: '))
mes = str(input('Digite seu mês de nascimento: '))
ano = str(input('Digite seu ano de nascimento: '))
peso = float(input('Digite sua peso: '))
email = input('Digite seu email: ')
data_comp = ('Data de nascimento: ', dia, mes, ano)
print('{} /{} /{}'.format(dia, mes, ano))
print('x'*50)
print('Confira suas informações')
lista = (nome, peso, data_comp, email)
print(lista)






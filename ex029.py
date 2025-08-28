velo1 = int((input('Digite a sua velocidade: ')))
print('Sua velocidade foi de {} km/h'.format(velo1))
velo = 80
novavelo = (velo1-velo)*7
if velo1 >velo:
    print('Você excedeu o limite de velocidade e será multado!')
    print('A sua multa é de R${},00 reais'.format(novavelo))
else:
    print('Dentro do permitido')

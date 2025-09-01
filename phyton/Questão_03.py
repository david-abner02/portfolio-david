#Bem-vindo com nome e sobrenome
print('Bem-vindo a Fábrica de Camisetas do David Abner')
#Tabela de camisetas
print('Escolha o modelo desejado:')
print('MCS - Camiseta Manga Curta Simples')
print('MLS - Camiseta Manga Longa Simples')
print('MCE - Camiseta Manga Curta Com Estampa')
print('MLE - Camiseta Manga Longa Com Estampa')

#Função de escolha do modelo
def escolha_modelo():
 while True:
  modelo = (input('>> ')).upper()
  if modelo == 'MCS':
    return 1.80
  elif modelo == 'MLS':
    return 2.10
  elif modelo == 'MCE':
    return 2.90
  elif modelo == 'MLE':
    return 3.20
  else:
    print('Modelo inválido. Tente novamente')


#Função para receber o numero de camisetas e para aplicar o desconto
def num_camisetas():
  while True:
   try:
    quantidade = int(input('Entre com o numero de camisetas: '))
    if quantidade > 20000:
      print('Não aceitamos tantas camisetas de uma vez.')
    elif quantidade < 0:
      print('Quantidade inválida')
    else:
      if quantidade < 20:
        desconto = 0
      elif quantidade < 200:
        desconto = 0.05
      elif quantidade < 2000:
        desconto = 0.07
      else:
        desconto = 0.12
      return quantidade, desconto
   except ValueError:
    print('Quantidade invalida. insira um numero inteiro')

#Função para escolher o frete
def frete():
  while True:
    print('''Escolha o tipo de frete:
      0 - Frete por Transportadora - R$ 100.00
      1 - Frete por Sedex - R$ 200.00
      2 - Retirar pedido na fabrica - R$ 0.00''')
    tipo = input('>> ')
    if tipo == '0':
      return 100
    elif tipo == '1':
      return 200
    elif tipo == '2':
      return 0
    else:
      print('Opção de frete invalida. Tente novamente.')




#Execução principal
escolhaModelo = escolha_modelo()
numeroCamisetas, desconto = num_camisetas()
valorFrete = frete()

#Calcula o valor com desconto
subtotal = escolhaModelo * numeroCamisetas
valorDoDesconto = subtotal - (subtotal * desconto)

#Soma com o frete
total = valorDoDesconto + valorFrete

#Resultado final
print(f'\nResumo do Pedido:')
print(f'Subtotal: R$ {subtotal:.2f}')
print(f'Desconto aplicado: {desconto * 100:.0f}%')
print(f'Frete: R$ {valorFrete:.2f}')
print(f'Total a pagar: R$ {total:.2f}')

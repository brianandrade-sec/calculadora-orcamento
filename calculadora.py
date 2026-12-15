#Calculadora de orçamento para gráfica
#Os custos abaixo são de exemplo (não são os preços reais dos fornecedores)

#informação adicional dos cartões de visita
#1. Todos os calculos foram feitos com papel couché 300g e verniz total
#2. Os cartões tem um prazo de 5 dias úteis contando com a aprovação e o frete
#ccartao4x0x500=40
#ccartao4x0x1000=50
#ccartao4x4x500=50
#ccartao4x4x1000=60
#informação adicional dos panfletos
#1. Todos os calculos foram feitos com papel couché 90g e verniz total
#2. Os panfletos tem um prazo de 3 dias úteis contando com a aprovação e o frete
#cpanfleto4x0x500x14x10=80
#cpanfleto4x4x500x14x10=100
#cpanfleto4x0x1000x14x10=90
#cpanfleto4x4x1000x14x10=110
#cpanfleto4x0x2500x14x10=130
#cpanfleto4x4x2500x14x10=150
#cpanfleto4x0x5000x14x10=200
#cpanfleto4x4x5000x14x10=230
#tamanho 20x14 cm
#cpanfleto4x0x500x20x14=150
#cpanfleto4x4x500x20x14=180
#cpanfleto4x0x1000x20x14=170
#cpanfleto4x4x1000x20x14=200
#informação adicional das etiquetas
#1. Todos os calculos foram feitos com vinil e resistentes a agua
#2. As etiquetas tem um prazo de 10 dias (não necessariamente uteis) contando com a aprovação e o frete
#cetiqueta4x0x1000x2c5=50
#cetiqueta4x0x500x4=50
#cetiqueta4x0x1000x4=70
#cetiqueta4x0x1000x5x3=80
#informação adicional dos blocos/talões
#1. Todos os calculos foram feitos com papel sulfite 75g
#2. Os talões tem um prazo de 3 dias
#3. Todos com fabricação própria
#ctalao4x0x1x14x10=20
#ctalao4x0x3x14x10=45
#ctalao4x0x5x14x10=60

#inicio do sistema e apresentação
print('=' * 30)
print('  \033[0;30;44mS I S T E M A    Z E T T A\033[m')
print('=' * 30)

#Colocando informações do cliente
nome = input('Digite o nome do cliente: ')

#Colocando porcentagem de lucro desejada (aceita 30 ou 30%)
lucro = input('Digite o lucro desejado (%): ')
lucro = float(lucro.replace('%', '').replace(',', '.'))

#Escolhendo o produto
print('Qual será o orçamento? \n Selecione um dos produtos cadastrados:')
print('[1] CARTÕES DE VISITA')
print('[2] PANFLETOS')
print('[3] ETIQUETAS')
print('[4] TALÕES')
eproduto = int(input('Qual será o produto? '))
while eproduto not in (1, 2, 3, 4):
    eproduto = int(input('Opção inválida. Digite 1, 2, 3 ou 4: '))

if eproduto == 1:
    produto = 'CARTÕES DE VISITA'
    detalhes = 'Papel couché 300g com verniz total'
    prazo = '5 dias úteis após a aprovação'
elif eproduto == 2:
    produto = 'PANFLETOS'
    detalhes = 'Papel couché 90g com verniz total'
    prazo = '3 dias úteis após a aprovação'
elif eproduto == 3:
    produto = 'ETIQUETAS'
    detalhes = 'Vinil resistente à água'
    prazo = '10 dias após a aprovação'
else:
    produto = 'TALÕES'
    detalhes = 'Papel sulfite 75g'
    prazo = '3 dias após a aprovação'

#Escolhendo a quantidade
if eproduto == 4:
    print(f'Você selecionou {produto},\n agora escolha quantos blocos (1, 3 ou 5)')
    quantidade = int(input('Quantidade de blocos: '))
    while quantidade not in (1, 3, 5):
        quantidade = int(input('O talão é vendido em 1, 3 ou 5 blocos: '))
else:
    print(f'Você selecionou {produto},\n agora escreva com apenas números a quantidade desejada')
    quantidade = int(input('Quantidade desejada: '))

#escolhendo as cores (só cartões e panfletos tem 4x4)
cores = 'CORES 4x0'
if eproduto == 1 or eproduto == 2:
    print(f'Você selecionou {quantidade},\n agora selecione a forma de impressão:')
    print('[1] Cores 4x0')
    print('[2] Cores 4x4')
    ecores = int(input('Qual a forma de impressão? '))
    if ecores == 2:
        cores = 'CORES 4x4'

#escolhendo o tamanho
etamanho = 0
if eproduto == 2:
    print(f'Você escolheu {cores}, agora selecione o tamanho dos {produto}:')
    print('[1] 14x10 CM')
    print('[2] 20x14 CM')
    etamanho = int(input('Qual será o tamanho do produto? '))
elif eproduto == 3:
    print(f'Agora selecione o tamanho das {produto}:')
    print('[1] 2,5 CM')
    print('[2] 4 CM')
    print('[3] 5x3 CM')
    etamanho = int(input('Qual será o tamanho do produto? '))

#Definindo preço dos cartões de visita
custo = 0
if eproduto == 1 and quantidade <= 500 and cores == 'CORES 4x0':
    custo = 40
elif eproduto == 1 and quantidade <= 1000 and cores == 'CORES 4x0':
    custo = 50
elif eproduto == 1 and quantidade <= 500 and cores == 'CORES 4x4':
    custo = 50
elif eproduto == 1 and quantidade <= 1000 and cores == 'CORES 4x4':
    custo = 60
#Definindo preço dos panfletos 14x10cm
elif eproduto == 2 and etamanho == 1 and quantidade <= 500 and cores == 'CORES 4x0':
    custo = 80
elif eproduto == 2 and etamanho == 1 and quantidade <= 1000 and cores == 'CORES 4x0':
    custo = 90
elif eproduto == 2 and etamanho == 1 and quantidade <= 2500 and cores == 'CORES 4x0':
    custo = 130
elif eproduto == 2 and etamanho == 1 and quantidade <= 5000 and cores == 'CORES 4x0':
    custo = 200
elif eproduto == 2 and etamanho == 1 and quantidade <= 500 and cores == 'CORES 4x4':
    custo = 100
elif eproduto == 2 and etamanho == 1 and quantidade <= 1000 and cores == 'CORES 4x4':
    custo = 110
elif eproduto == 2 and etamanho == 1 and quantidade <= 2500 and cores == 'CORES 4x4':
    custo = 150
elif eproduto == 2 and etamanho == 1 and quantidade <= 5000 and cores == 'CORES 4x4':
    custo = 230
#Definindo preço dos panfletos 20x14cm
elif eproduto == 2 and etamanho == 2 and quantidade <= 500 and cores == 'CORES 4x0':
    custo = 150
elif eproduto == 2 and etamanho == 2 and quantidade <= 1000 and cores == 'CORES 4x0':
    custo = 170
elif eproduto == 2 and etamanho == 2 and quantidade <= 500 and cores == 'CORES 4x4':
    custo = 180
elif eproduto == 2 and etamanho == 2 and quantidade <= 1000 and cores == 'CORES 4x4':
    custo = 200
#Definindo preço das etiquetas
elif eproduto == 3 and etamanho == 1 and quantidade <= 1000:
    custo = 50
elif eproduto == 3 and etamanho == 2 and quantidade <= 500:
    custo = 50
elif eproduto == 3 and etamanho == 2 and quantidade <= 1000:
    custo = 70
elif eproduto == 3 and etamanho == 3 and quantidade <= 1000:
    custo = 80
#Definindo preço dos talões
elif eproduto == 4 and quantidade == 1:
    custo = 20
elif eproduto == 4 and quantidade == 3:
    custo = 45
elif eproduto == 4 and quantidade == 5:
    custo = 60

#Se não achou preço, a quantidade ou o tamanho não estão na tabela
if custo == 0:
    print('Não tem preço cadastrado para essa quantidade ou tamanho. Confira a tabela e tente de novo.')
else:
    #Montagem do lucro
    preco = custo + (custo * lucro / 100)

    #Montagem do orçamento
    if eproduto == 4:
        unidade = 'blocos'
        if quantidade == 1:
            unidade = 'bloco'
    else:
        unidade = 'unidades'

    if eproduto == 1 or eproduto == 2:
        print(f'Orçamento foi concluído! \n{quantidade} {unidade} de {produto} nas {cores} ficam com custo de R$ {custo:.2f}', end=' ')
    else:
        print(f'Orçamento foi concluído! \n{quantidade} {unidade} de {produto} ficam com custo de R$ {custo:.2f}', end=' ')
    print(f'e com o lucro de {lucro:.0f}% vão sair para o cliente por R$ {preco:.2f}')

    #Mensagem para orçamento
    print()
    print('MENSAGEM PRONTA PARA COLAR NO CHAT:')
    print()
    print(f'Perfeito, *{nome}!*\nDei uma olhada no que você pediu:\n{produto}\n{quantidade} {unidade}\n{detalhes}\nPrazo: {prazo}\nO valor fica em R$ {preco:.2f}.\n*O que você achou? Quer ajustar alguma coisa ou já tá dentro do que você imaginava?*')

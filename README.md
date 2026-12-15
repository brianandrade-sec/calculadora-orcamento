# Calculadora de Orçamento para Gráfica

Programa com janela (Tkinter) que fiz para agilizar orçamentos de uma gráfica.

Antes eu fazia as contas na mão e digitava a mensagem para o cliente toda vez. Com o programa eu escolho o produto, a quantidade e a margem de lucro, e ele calcula o preço e monta a mensagem pronta para mandar no WhatsApp.

Os preços que estão no código são só de exemplo.

## Como rodar

Precisa do Python 3. O Tkinter já vem com o Python no Windows.

```
pip install -r requirements.txt
python calculadora.py
```

A biblioteca `pyperclip` é usada para copiar a mensagem. Se ela não estiver instalada, o programa usa a área de transferência do próprio Tkinter.

## Como usar

1. Digita o nome do cliente
2. Escolhe o produto (cartão de visita, panfleto, etiqueta ou talão)
3. Coloca a quantidade, a cor (4x0 é frente colorida, 4x4 é frente e verso) e o lucro em %
4. Clica em Adicionar (ou vai dando Enter: ele passa para o próximo campo e, no último, adiciona o item)
5. Repete para os outros itens
6. Clica em Copiar Mensagem e cola no WhatsApp

Embaixo da tabela aparece o total para o cliente, o custo e o lucro do pedido. Dá para remover um item selecionando ele na tabela.

Exemplo da mensagem gerada (1.000 cartões 4x4 com 50% de lucro e 1 talão):

```
Perfeito, *Ana!*
Dei uma olhada no que você pediu:

Produto: Cartões de Visita
Quantidade: 1000 unidades
Detalhes: 4x4 | Couché 300g | Verniz total
Valor: R$ 90,00

Produto: Talão
Quantidade: 1 bloco
Detalhes: Papel sulfite 75g | 100 folhas por bloco
Valor: R$ 20,00

Total: R$ 110,00

O que você achou? Quer ajustar alguma coisa ou já tá dentro do que você imaginava?
```

## Como o preço é calculado

Cada produto tem uma tabela de preço por faixa de quantidade. O programa pega a primeira faixa que cobre a quantidade pedida (por exemplo, 300 cartões usam o preço de 500) e soma a porcentagem de lucro em cima do custo.

O talão é vendido por blocos (1, 3 ou 5) e não tem lucro somado.

Se algo estiver errado (quantidade acima da tabela, talão com 2 blocos, lucro negativo, letra no lugar de número), o programa mostra o motivo em vez de um erro genérico.

## Organização do código

| Arquivo | O que tem |
|---|---|
| `orcamento.py` | Tabela de preços e as contas (sem interface) |
| `calculadora.py` | A janela em Tkinter |
| `test_orcamento.py` | Testes das contas |

Separei as contas da janela para conseguir testar os cálculos sozinhos. Para rodar os testes:

```
python -m unittest
```

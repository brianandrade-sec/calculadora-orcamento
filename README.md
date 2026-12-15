# Calculadora de Orçamento para Gráfica

Programa de terminal em Python que fiz para agilizar orçamentos de uma gráfica.

Antes eu fazia as contas na mão e digitava a mensagem para o cliente toda vez. Com o programa eu digito o nome do cliente, o lucro, o produto e a quantidade, e ele calcula o preço e monta a mensagem pronta para mandar no WhatsApp.

Os custos que estão no código são de exemplo, não são os preços reais dos fornecedores.

## Como rodar

Precisa só do Python 3, sem nenhuma biblioteca extra.

```
python calculadora.py
```

## Produtos

- Cartões de visita (4x0 ou 4x4, até 1000 unidades)
- Panfletos 14x10 cm (até 5000) e 20x14 cm (até 1000), 4x0 ou 4x4
- Etiquetas de 2,5 cm, 4 cm e 5x3 cm (até 1000)
- Talões em 1, 3 ou 5 blocos

4x0 é impressão colorida só na frente e 4x4 é frente e verso.

## Como o preço é calculado

Cada produto tem um custo por faixa de quantidade. O programa usa a faixa que cobre a quantidade pedida (por exemplo, 800 cartões usam o preço de 1000) e soma o lucro em porcentagem em cima do custo. O lucro pode ser digitado com ou sem o sinal de %.

Se a quantidade ou o tamanho não estiverem na tabela, o programa avisa em vez de dar erro.

## Exemplo

800 cartões 4x4 com 50% de lucro:

```
Perfeito, *Ana!*
Dei uma olhada no que você pediu:
CARTÕES DE VISITA
800 unidades
Papel couché 300g com verniz total
Prazo: 5 dias úteis após a aprovação
O valor fica em R$ 90.00.
*O que você achou? Quer ajustar alguma coisa ou já tá dentro do que você imaginava?*
```

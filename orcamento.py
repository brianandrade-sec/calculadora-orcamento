"""Regras de preço da calculadora (sem interface).

Fica separado da janela para dar para testar as contas sozinhas.
Os preços são só de exemplo (não são os preços reais).
"""

PRECOS = {
    "Cartões de Visita": {
        "4x0": {500: 40, 1000: 50},
        "4x4": {500: 50, 1000: 60},
    },
    "Panfleto 14x10": {
        "4x0": {500: 80, 1000: 90, 2500: 130, 5000: 200},
        "4x4": {500: 100, 1000: 110, 2500: 150, 5000: 230},
    },
    "Panfleto 20x14": {
        "4x0": {500: 150, 1000: 170},
        "4x4": {500: 180, 1000: 200},
    },
    "Etiqueta 2.5cm": {1000: 50},
    "Etiqueta 4cm": {500: 50, 1000: 70},
    "Etiqueta 5x3cm": {1000: 80},
    "Talão": {1: 20, 3: 45, 5: 60},
}

PRODUTOS = list(PRECOS.keys())
CORES = ["4x0", "4x4"]


def usa_cor(produto):
    """Cartões e panfletos têm preço diferente para 4x0 e 4x4."""
    return produto == "Cartões de Visita" or "Panfleto" in produto


def usa_lucro(produto):
    """O talão é vendido pelo preço da tabela, sem lucro somado."""
    return produto != "Talão"


def buscar_preco(tabela, qtd):
    """Pega a primeira faixa que cobre a quantidade (300 usa o preço de 500)."""
    for faixa in sorted(tabela):
        if qtd <= faixa:
            return tabela[faixa]
    return None


def calcular_item(produto, qtd, cor="4x0", lucro=0):
    """Calcula um item do orçamento.

    Devolve um dicionário com produto, qtd, detalhes, custo, preco e lucro.
    Se algum dado estiver errado, levanta ValueError com a explicação.
    """
    if produto not in PRECOS:
        raise ValueError("Escolha um produto da lista.")

    if qtd <= 0:
        raise ValueError("A quantidade tem que ser maior que zero.")

    if not usa_lucro(produto):
        lucro = 0
    elif lucro < 0:
        raise ValueError("O lucro não pode ser negativo.")

    if produto == "Talão":
        if qtd not in PRECOS["Talão"]:
            raise ValueError("O talão é vendido em 1, 3 ou 5 blocos.")
        custo = PRECOS["Talão"][qtd]
        detalhes = "Papel sulfite 75g | 100 folhas por bloco"

    elif usa_cor(produto):
        if cor not in CORES:
            raise ValueError("Escolha a cor: 4x0 ou 4x4.")
        custo = buscar_preco(PRECOS[produto][cor], qtd)
        papel = "Couché 300g" if produto == "Cartões de Visita" else "Couché 90g"
        detalhes = f"{cor} | {papel} | Verniz total"

    else:  # etiquetas
        custo = buscar_preco(PRECOS[produto], qtd)
        detalhes = "Vinil resistente à água"

    if custo is None:
        maximo = max(PRECOS[produto][cor] if usa_cor(produto) else PRECOS[produto])
        raise ValueError(f"A tabela de {produto} vai até {maximo} unidades.")

    preco = round(custo * (1 + lucro / 100), 2)

    return {
        "produto": produto,
        "qtd": qtd,
        "detalhes": detalhes,
        "custo": custo,
        "preco": preco,
        "lucro": round(preco - custo, 2),
    }


def totais(itens):
    """Soma o total para o cliente, o custo e o lucro do pedido."""
    cliente = round(sum(item["preco"] for item in itens), 2)
    custo = round(sum(item["custo"] for item in itens), 2)
    return cliente, custo, round(cliente - custo, 2)


def gerar_mensagem(nome, itens):
    """Monta a mensagem pronta para colar no WhatsApp."""
    nome = nome.strip() or "cliente"
    linhas = [f"Perfeito, *{nome}!*", "Dei uma olhada no que você pediu:", ""]

    for item in itens:
        unidade = "bloco" if item["produto"] == "Talão" else "unidade"
        if item["qtd"] > 1:
            unidade += "s"
        linhas += [
            f"Produto: {item['produto']}",
            f"Quantidade: {item['qtd']} {unidade}",
            f"Detalhes: {item['detalhes']}",
            f"Valor: {formatar_reais(item['preco'])}",
            "",
        ]

    total_cliente, _, _ = totais(itens)
    linhas += [
        f"Total: {formatar_reais(total_cliente)}",
        "",
        "O que você achou? Quer ajustar alguma coisa ou já tá dentro do que "
        "você imaginava?",
    ]
    return "\n".join(linhas)


def formatar_reais(valor):
    """1234.5 -> 'R$ 1.234,50' (padrão brasileiro)."""
    texto = f"{valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return f"R$ {texto}"

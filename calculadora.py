"""Calculadora de orçamento para gráfica (janela em Tkinter).

As contas ficam em orcamento.py; aqui fica só a janela.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from orcamento import (
    CORES,
    PRODUTOS,
    calcular_item,
    formatar_reais,
    gerar_mensagem,
    totais,
    usa_cor,
    usa_lucro,
)

try:
    import pyperclip
except ImportError:  # sem pyperclip, usa a área de transferência do próprio Tk
    pyperclip = None


class Calculadora:
    def __init__(self, janela):
        self.janela = janela
        self.itens = []

        janela.title("Calculadora de Orçamento")
        janela.geometry("700x520")

        self.montar_formulario()
        self.montar_tabela()
        self.montar_rodape()
        self.atualizar_resumo()

        self.nome_entry.focus()

    # ================== JANELA ==================

    def montar_formulario(self):
        frame = ttk.Frame(self.janela)
        frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame, text="Cliente").grid(row=0, column=0, sticky="w")
        self.nome_entry = ttk.Entry(frame)
        self.nome_entry.grid(row=0, column=1, pady=2)

        ttk.Label(frame, text="Produto").grid(row=1, column=0, sticky="w")
        self.produto_var = tk.StringVar()
        self.produto_menu = ttk.Combobox(
            frame, textvariable=self.produto_var, values=PRODUTOS, state="readonly"
        )
        self.produto_menu.grid(row=1, column=1, pady=2)
        self.produto_menu.bind("<<ComboboxSelected>>", self.atualizar_campos)

        self.qtd_label = ttk.Label(frame, text="Quantidade")
        self.qtd_label.grid(row=2, column=0, sticky="w")
        self.qtd_entry = ttk.Entry(frame)
        self.qtd_entry.grid(row=2, column=1, pady=2)

        self.cor_label = ttk.Label(frame, text="Cor")
        self.cor_label.grid(row=3, column=0, sticky="w")
        self.cor_var = tk.StringVar(value=CORES[0])
        self.cor_menu = ttk.Combobox(
            frame, textvariable=self.cor_var, values=CORES, state="readonly"
        )
        self.cor_menu.grid(row=3, column=1, pady=2)

        self.lucro_label = ttk.Label(frame, text="Lucro (%)")
        self.lucro_label.grid(row=4, column=0, sticky="w")
        self.lucro_entry = ttk.Entry(frame)
        self.lucro_entry.grid(row=4, column=1, pady=2)

        ttk.Button(frame, text="Adicionar", command=self.adicionar).grid(
            row=5, column=0, columnspan=2, pady=5
        )

        # Enter passa para o próximo campo visível; no último, adiciona o item
        self.nome_entry.bind("<Return>", lambda e: self.produto_menu.focus())
        self.produto_menu.bind(
            "<Down>", lambda e: self.produto_menu.event_generate("<Button-1>")
        )
        self.produto_menu.bind("<Return>", lambda e: self.qtd_entry.focus())
        self.qtd_entry.bind("<Return>", self.depois_da_quantidade)
        self.cor_menu.bind("<Return>", self.depois_da_cor)
        self.lucro_entry.bind("<Return>", self.adicionar)

    def montar_tabela(self):
        frame = ttk.Frame(self.janela)
        frame.pack(fill="both", expand=True, padx=10)

        self.tree = ttk.Treeview(
            frame, columns=("Produto", "Qtd", "Preço"), show="headings"
        )
        for coluna in ("Produto", "Qtd", "Preço"):
            self.tree.heading(coluna, text=coluna)
        self.tree.pack(fill="both", expand=True)

    def montar_rodape(self):
        frame = ttk.Frame(self.janela)
        frame.pack(fill="x", padx=10, pady=10)

        self.resumo_var = tk.StringVar()
        ttk.Label(frame, textvariable=self.resumo_var).pack()

        ttk.Button(frame, text="Remover Item", command=self.remover).pack(
            side="left", padx=5
        )
        ttk.Button(frame, text="Copiar Mensagem", command=self.copiar_msg).pack(
            side="left", padx=5
        )
        ttk.Button(
            frame, text="Visualizar Mensagem", command=self.visualizar_msg
        ).pack(side="left")

    # ================== AÇÕES ==================

    def atualizar_campos(self, event=None):
        produto = self.produto_var.get()

        for widget in (self.cor_label, self.cor_menu):
            widget.grid() if usa_cor(produto) else widget.grid_remove()

        for widget in (self.lucro_label, self.lucro_entry):
            widget.grid() if usa_lucro(produto) else widget.grid_remove()

        texto = "Blocos (1, 3 ou 5)" if produto == "Talão" else "Quantidade"
        self.qtd_label.config(text=texto)

    def depois_da_quantidade(self, event=None):
        produto = self.produto_var.get()
        if usa_cor(produto):
            self.cor_menu.focus()
        elif usa_lucro(produto):
            self.lucro_entry.focus()
        else:
            self.adicionar()

    def depois_da_cor(self, event=None):
        self.lucro_entry.focus()

    def adicionar(self, event=None):
        produto = self.produto_var.get()

        try:
            qtd = int(self.qtd_entry.get())
        except ValueError:
            messagebox.showerror("Erro", "Digite a quantidade só com números.")
            return

        lucro = 0
        if usa_lucro(produto):
            texto = self.lucro_entry.get().replace(",", ".").strip()
            try:
                lucro = float(texto) if texto else 0
            except ValueError:
                messagebox.showerror("Erro", "Digite o lucro só com números.")
                return

        try:
            item = calcular_item(produto, qtd, self.cor_var.get(), lucro)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return

        self.itens.append(item)
        self.tree.insert(
            "", "end", values=(produto, qtd, formatar_reais(item["preco"]))
        )
        self.atualizar_resumo()

        self.qtd_entry.delete(0, tk.END)
        self.qtd_entry.focus()

    def remover(self):
        selecionado = self.tree.selection()
        if not selecionado:
            return

        indice = self.tree.index(selecionado[0])
        self.itens.pop(indice)
        self.tree.delete(selecionado[0])
        self.atualizar_resumo()

    def atualizar_resumo(self):
        cliente, custo, lucro = totais(self.itens)
        self.resumo_var.set(
            f"Cliente: {formatar_reais(cliente)}   "
            f"Custo: {formatar_reais(custo)}   "
            f"Lucro: {formatar_reais(lucro)}"
        )

    def mensagem(self):
        if not self.itens:
            messagebox.showinfo("Mensagem", "Adicione pelo menos um item.")
            return None
        return gerar_mensagem(self.nome_entry.get(), self.itens)

    def copiar_msg(self):
        msg = self.mensagem()
        if msg is None:
            return

        if pyperclip:
            pyperclip.copy(msg)
        else:
            self.janela.clipboard_clear()
            self.janela.clipboard_append(msg)

        messagebox.showinfo("Copiado", "Mensagem copiada!")

    def visualizar_msg(self):
        msg = self.mensagem()
        if msg is not None:
            messagebox.showinfo("Mensagem", msg)


if __name__ == "__main__":
    janela = tk.Tk()
    Calculadora(janela)
    janela.mainloop()

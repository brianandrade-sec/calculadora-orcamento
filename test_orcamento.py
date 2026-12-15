"""Testes das contas. Rodar com: python -m unittest"""

import unittest

from orcamento import buscar_preco, calcular_item, formatar_reais, gerar_mensagem, totais


class TestBuscarPreco(unittest.TestCase):
    def test_usa_a_primeira_faixa_que_cobre_a_quantidade(self):
        tabela = {500: 40, 1000: 50}
        self.assertEqual(buscar_preco(tabela, 300), 40)
        self.assertEqual(buscar_preco(tabela, 500), 40)
        self.assertEqual(buscar_preco(tabela, 501), 50)

    def test_acima_da_tabela_devolve_none(self):
        self.assertIsNone(buscar_preco({500: 40, 1000: 50}, 1001))


class TestCalcularItem(unittest.TestCase):
    def test_cartao_com_lucro(self):
        item = calcular_item("Cartões de Visita", 300, "4x0", 50)
        self.assertEqual(item["custo"], 40)
        self.assertEqual(item["preco"], 60)
        self.assertEqual(item["lucro"], 20)
        self.assertIn("Couché 300g", item["detalhes"])

    def test_panfleto_frente_e_verso(self):
        item = calcular_item("Panfleto 14x10", 2000, "4x4", 10)
        self.assertEqual(item["custo"], 150)
        self.assertEqual(item["preco"], 165)

    def test_etiqueta_ignora_a_cor(self):
        item = calcular_item("Etiqueta 4cm", 800, "4x4", 0)
        self.assertEqual(item["custo"], 70)

    def test_talao_nao_soma_lucro(self):
        item = calcular_item("Talão", 3, lucro=100)
        self.assertEqual(item["preco"], 45)
        self.assertEqual(item["lucro"], 0)

    def test_erros_com_mensagem_clara(self):
        casos = [
            ("", 100, "4x0", 0),                     # sem produto
            ("Talão", 2, "4x0", 0),                  # blocos que não existem
            ("Cartões de Visita", 0, "4x0", 0),      # quantidade zero
            ("Cartões de Visita", 5000, "4x0", 0),   # acima da tabela
            ("Cartões de Visita", 100, "4x0", -10),  # lucro negativo
        ]
        for caso in casos:
            with self.subTest(caso=caso):
                with self.assertRaises(ValueError):
                    calcular_item(*caso)


class TestMensagem(unittest.TestCase):
    def test_totais_e_mensagem(self):
        itens = [
            calcular_item("Cartões de Visita", 1000, "4x4", 50),  # 60 -> 90
            calcular_item("Talão", 1),                            # 20
        ]
        self.assertEqual(totais(itens), (110, 80, 30))

        msg = gerar_mensagem("Ana", itens)
        self.assertIn("Perfeito, *Ana!*", msg)
        self.assertIn("Quantidade: 1 bloco\n", msg)
        self.assertIn("Total: R$ 110,00", msg)

    def test_formato_brasileiro(self):
        self.assertEqual(formatar_reais(1234.5), "R$ 1.234,50")


if __name__ == "__main__":
    unittest.main()

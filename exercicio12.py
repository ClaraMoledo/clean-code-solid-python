# Exercício 12 — Refatorando um cadastro de produtos

class Produto:
    def __init__(self, nome, preco, categoria, quantidade_estoque):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
        self.quantidade_estoque = quantidade_estoque


class GerenciadorProdutos:
    def __init__(self):
        self.produtos = []

    def cadastrar_produto(self, produto):
        self.produtos.append(produto)

    def listar_produtos(self):
        for produto in self.produtos:
            print(
                f"{produto.nome} | "
                f"R$ {produto.preco} | "
                f"{produto.categoria} | "
                f"Estoque: {produto.quantidade_estoque}"
            )

    def calcular_valor_total_estoque(self):
        total = 0

        for produto in self.produtos:
            total += (
                produto.preco *
                produto.quantidade_estoque
            )

        return total


produto1 = Produto("Mouse", 100, "Periférico", 10)
produto2 = Produto("Teclado", 200, "Periférico", 5)

gerenciador = GerenciadorProdutos()

gerenciador.cadastrar_produto(produto1)
gerenciador.cadastrar_produto(produto2)

gerenciador.listar_produtos()

print(
    "Valor total em estoque:",
    gerenciador.calcular_valor_total_estoque()
)
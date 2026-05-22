# EExercício 15 — Mini projeto: sistema de pedidos aplicando Clean Code e SOLID

from abc import ABC, abstractmethod


# =========================
# ENTIDADES
# =========================

class Cliente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email


class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ItemPedido:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def calcular_total(self):
        return self.produto.preco * self.quantidade


# =========================
# DESCONTOS
# =========================

class Desconto(ABC):
    @abstractmethod
    def aplicar(self, valor):
        pass


class DescontoPadrao(Desconto):
    def aplicar(self, valor):
        return valor * 0.10


# =========================
# PAGAMENTOS
# =========================

class FormaPagamento(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass


class PagamentoPix(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento via Pix: R$ {valor}")


class PagamentoCartao(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento no cartão: R$ {valor}")


# =========================
# NOTIFICAÇÕES
# =========================

class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensagem):
        pass


class EmailNotificador(Notificador):
    def enviar(self, mensagem):
        print("E-mail enviado:", mensagem)


# =========================
# PEDIDO
# =========================

class Pedido:
    def __init__(
        self,
        cliente,
        desconto,
        pagamento,
        notificador
    ):
        self.cliente = cliente
        self.desconto = desconto
        self.pagamento = pagamento
        self.notificador = notificador
        self.itens = []

    def adicionar_produto(self, produto, quantidade):
        item = ItemPedido(produto, quantidade)
        self.itens.append(item)

    def calcular_subtotal(self):
        subtotal = 0

        for item in self.itens:
            subtotal += item.calcular_total()

        return subtotal

    def calcular_total(self):
        subtotal = self.calcular_subtotal()
        desconto = self.desconto.aplicar(subtotal)

        return subtotal - desconto

    def finalizar_pedido(self):
        total = self.calcular_total()

        self.pagamento.pagar(total)

        self.notificador.enviar(
            f"Pedido finalizado para "
            f"{self.cliente.nome}"
        )


# =========================
# EXECUÇÃO
# =========================

cliente = Cliente("Clara", "clara@email.com")

produto1 = Produto("Mouse", 100)
produto2 = Produto("Teclado", 200)

pedido = Pedido(
    cliente,
    DescontoPadrao(),
    PagamentoPix(),
    EmailNotificador()
)

pedido.adicionar_produto(produto1, 2)
pedido.adicionar_produto(produto2, 1)

print("Subtotal:", pedido.calcular_subtotal())
print("Total:", pedido.calcular_total())

pedido.finalizar_pedido()
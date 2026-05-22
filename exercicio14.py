# Exercício 14 — Refatorando sistema de pagamento

from abc import ABC, abstractmethod


class FormaPagamento(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass


class PagamentoCartao(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento de R$ {valor} realizado no cartão.")


class PagamentoPix(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento de R$ {valor} realizado via Pix.")


class PagamentoBoleto(FormaPagamento):
    def pagar(self, valor):
        print(f"Boleto gerado no valor de R$ {valor}.")


class ProcessadorPagamento:
    def __init__(self, forma_pagamento):
        self.forma_pagamento = forma_pagamento

    def processar(self, valor):
        self.forma_pagamento.pagar(valor)


pagamento_pix = ProcessadorPagamento(
    PagamentoPix()
)

pagamento_pix.processar(300)
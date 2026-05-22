# Exercício 7 — Aplicando OCP em cálculo de desconto

from abc import ABC, abstractmethod


class Desconto(ABC):
    @abstractmethod
    def calcular(self, valor):
        pass


class DescontoComum(Desconto):
    def calcular(self, valor):
        return valor * 0.05


class DescontoVip(Desconto):
    def calcular(self, valor):
        return valor * 0.10


class DescontoPremium(Desconto):
    def calcular(self, valor):
        return valor * 0.15


def exibir_desconto(tipo_cliente, estrategia, valor):
    desconto = estrategia.calcular(valor)

    print(f"Cliente {tipo_cliente}")
    print(f"Desconto: R$ {desconto}")
    print("-" * 20)


valor = 1000

exibir_desconto("Comum", DescontoComum(), valor)
exibir_desconto("VIP", DescontoVip(), valor)
exibir_desconto("Premium", DescontoPremium(), valor)
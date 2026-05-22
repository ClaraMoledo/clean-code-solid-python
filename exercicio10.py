# Exercício 10 — Aplicando ISP em dispositivos eletrônicos

from abc import ABC, abstractmethod


class DispositivoEletronico(ABC):
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass


class Impressora(ABC):
    @abstractmethod
    def imprimir(self, documento):
        pass


class Scanner(ABC):
    @abstractmethod
    def escanear(self):
        pass


class ImpressoraMultifuncional(
    DispositivoEletronico,
    Impressora,
    Scanner
):
    def ligar(self):
        print("Impressora ligada")

    def desligar(self):
        print("Impressora desligada")

    def imprimir(self, documento):
        print(f"Imprimindo: {documento}")

    def escanear(self):
        print("Escaneando documento")


class Lampada(DispositivoEletronico):
    def ligar(self):
        print("Lâmpada ligada")

    def desligar(self):
        print("Lâmpada desligada")


lampada = Lampada()
lampada.ligar()

multifuncional = ImpressoraMultifuncional()
multifuncional.imprimir("Trabalho.pdf")
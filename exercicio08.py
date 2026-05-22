# Exercício 8 — Aplicando LSP em formas geométricas

from abc import ABC, abstractmethod
import math


class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self):
        pass


class Retangulo(FormaGeometrica):
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def calcular_area(self):
        return self.largura * self.altura


class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2


class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * (self.raio ** 2)


def exibir_areas(formas):
    for forma in formas:
        print("Área:", forma.calcular_area())


formas = [
    Retangulo(10, 5),
    Quadrado(4),
    Circulo(3)
]

exibir_areas(formas)
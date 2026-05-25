# Exercício 8 — Aplicando LSP em formas geométricas

from abc import ABC, abstractmethod
import math
 
 
class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
        pass
 
 
class Retangulo(FormaGeometrica):
    def __init__(self, largura: float, altura: float):
        self.largura = largura
        self.altura = altura
 
    def calcular_area(self) -> float:
        return self.largura * self.altura
 
 
class Quadrado(FormaGeometrica):
    def __init__(self, lado: float):
        self.lado = lado
 
    def calcular_area(self) -> float:
        return self.lado ** 2
 
class Circulo(FormaGeometrica):
    def __init__(self, raio: float):
        self.raio = raio
 
    def calcular_area(self) -> float:
        return math.pi * self.raio ** 2
 
 
def calcular_areas(formas: list[FormaGeometrica]) -> None:
    for forma in formas:
        print(f"{forma.__class__.__name__}: área = {forma.calcular_area():.2f}")
 
 
# Exemplo de uso
print("\n=== Exercício 8 ===")
formas = [Retangulo(4, 6), Quadrado(5), Circulo(3)]
calcular_areas(formas)
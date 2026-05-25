# Exercício 7 — Aplicando OCP em cálculo de desconto

from abc import ABC, abstractmethod

class RegraDesconto(ABC):
    @abstractmethod
    def calcular(self, valor: float) -> float:
        pass
 
class DescontoClienteComum(RegraDesconto):
    def calcular(self, valor: float) -> float:
        return valor * 0.05
 
class DescontoClienteVip(RegraDesconto):
    def calcular(self, valor: float) -> float:
        return valor * 0.10
 
class DescontoClientePremium(RegraDesconto):
    def calcular(self, valor: float) -> float:
        return valor * 0.15


# Para adicionar novo tipo: basta criar nova classe, sem alterar nada existente
class DescontoClienteParceiro(RegraDesconto):
    def calcular(self, valor: float) -> float:
        return valor * 0.20
 
def calcular_desconto(regra: RegraDesconto, valor: float) -> float:
    return regra.calcular(valor)
 
 
# Exemplo de uso
print("\n=== Exercício 7 ===")
valor = 200.0
print(f"Desconto comum:   R$ {calcular_desconto(DescontoClienteComum(), valor):.2f}")
print(f"Desconto VIP:     R$ {calcular_desconto(DescontoClienteVip(), valor):.2f}")
print(f"Desconto premium: R$ {calcular_desconto(DescontoClientePremium(), valor):.2f}")
print(f"Desconto parceiro:R$ {calcular_desconto(DescontoClienteParceiro(), valor):.2f}")
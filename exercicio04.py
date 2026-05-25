# Exercício 4 — Evitando números mágicos

 
VALOR_MINIMO_FRETE_GRATIS = 200.0
VALOR_PADRAO_FRETE = 25.0
 
 
def calcular_frete(valor_compra: float) -> float:
    if valor_compra >= VALOR_MINIMO_FRETE_GRATIS:
        return 0.0
    return VALOR_PADRAO_FRETE
 
 
# Exemplo de uso
print("\n=== Exercício 4 ===")
print(f"Frete para compra de R$ 150: R$ {calcular_frete(150):.2f}")
print(f"Frete para compra de R$ 250: R$ {calcular_frete(250):.2f}")
 
 
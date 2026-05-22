# Exercício 4 — Evitando números mágicos

VALOR_MINIMO_FRETE_GRATIS = 200
VALOR_PADRAO_FRETE = 25


def calcular_frete(valor_compra):
    if valor_compra >= VALOR_MINIMO_FRETE_GRATIS:
        return 0

    return VALOR_PADRAO_FRETE


print(calcular_frete(250))
print(calcular_frete(100))
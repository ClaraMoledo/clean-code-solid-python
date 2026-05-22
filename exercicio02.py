# Exercício 2 — Removendo código duplicado

def calcular_preco_final(preco, taxa_desconto):
    desconto = preco * taxa_desconto
    return preco - desconto


preco_final_1 = calcular_preco_final(100, 0.10)
preco_final_2 = calcular_preco_final(250, 0.10)
preco_final_3 = calcular_preco_final(80, 0.10)

print(preco_final_1)
print(preco_final_2)
print(preco_final_3)
# Exercício 2 — Removendo código duplicado

def calcular_preco_com_desconto(preco: float, taxa_desconto: float) -> float:
    desconto = preco * taxa_desconto
    return preco - desconto
 
 
# Exemplo de uso
print("\n=== Exercício 2 ===")
preco_final_1 = calcular_preco_com_desconto(100, 0.10)
preco_final_2 = calcular_preco_com_desconto(250, 0.10)
preco_final_3 = calcular_preco_com_desconto(80, 0.10)
print(f"Produto 1: R$ {preco_final_1:.2f}")
print(f"Produto 2: R$ {preco_final_2:.2f}")
print(f"Produto 3: R$ {preco_final_3:.2f}")
 
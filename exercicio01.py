# Exercício 1 — Nomes significativos
def calcular_valor_total(quantidade_itens: int, preco_unitario: float) -> float:
    return quantidade_itens * preco_unitario
 
 
# Exemplo de uso
print("=== Exercício 1 ===")
total = calcular_valor_total(quantidade_itens=3, preco_unitario=49.90)
print(f"Valor total da compra: R$ {total:.2f}")
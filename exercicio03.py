# Exercício 3 — Função com responsabilidade única

def calcular_desconto_pedido(valor: float) -> float:
    if valor > 100:
        return valor * 0.1
    return 0.0
 
 
def calcular_valor_final(valor: float) -> float:
    desconto = calcular_desconto_pedido(valor)
    return valor - desconto
 
 
def exibir_dados_pedido(nome_cliente: str, valor: float) -> None:
    valor_final = calcular_valor_final(valor)
    print(f"Cliente: {nome_cliente}")
    print(f"Valor: R$ {valor:.2f}")
    print(f"Valor final: R$ {valor_final:.2f}")
 
 
# Exemplo de uso
print("\n=== Exercício 3 ===")
exibir_dados_pedido("João Silva", 150.00)
# Exercício 5 — Melhorando uma classe com muitos atributos soltos

class Cliente:
    def __init__(self, nome: str, email: str, telefone: str, cpf: str):
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cpf = cpf
 
    def exibir_dados(self) -> None:
        print(f"Nome:     {self.nome}")
        print(f"E-mail:   {self.email}")
        print(f"Telefone: {self.telefone}")
        print(f"CPF:      {self.cpf}")
 
 
# Exemplo de uso
print("\n=== Exercício 5 ===")
cliente1 = Cliente("Ana Lima", "ana@email.com", "(21) 99999-0001", "111.222.333-44")
cliente2 = Cliente("Carlos Souza", "carlos@email.com", "(21) 98888-0002", "555.666.777-88")
 
print("-- Cliente 1 --")
cliente1.exibir_dados()
print("-- Cliente 2 --")
cliente2.exibir_dados()
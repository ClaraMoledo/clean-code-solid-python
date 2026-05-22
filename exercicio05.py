# Exercício 5 — Melhorando uma classe com muitos atributos soltos

class Cliente:
    def __init__(self, nome, email, telefone, cpf):
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cpf = cpf


def exibir_dados_cliente(cliente):
    print("Nome:", cliente.nome)
    print("E-mail:", cliente.email)
    print("Telefone:", cliente.telefone)
    print("CPF:", cliente.cpf)
    print("-" * 30)


cliente1 = Cliente(
    "Clara",
    "clara@email.com",
    "(21) 99999-9999",
    "123.456.789-00"
)

cliente2 = Cliente(
    "João",
    "joao@email.com",
    "(21) 98888-8888",
    "987.654.321-00"
)

exibir_dados_cliente(cliente1)
exibir_dados_cliente(cliente2)
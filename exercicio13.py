# Exercício 13 — Sistema de biblioteca com Clean Code

from datetime import date


class Livro:
    def __init__(self, titulo):
        self.titulo = titulo


class Aluno:
    def __init__(self, nome):
        self.nome = nome


class Emprestimo:
    def __init__(self, aluno, livro):
        self.aluno = aluno
        self.livro = livro
        self.data_emprestimo = date.today()
        self.ativo = True

    def marcar_como_devolvido(self):
        self.ativo = False


class Biblioteca:
    def __init__(self):
        self.emprestimos = []

    def adicionar_emprestimo(self, emprestimo):
        self.emprestimos.append(emprestimo)

    def listar_emprestimos_ativos(self):
        for emprestimo in self.emprestimos:
            if emprestimo.ativo:
                print(
                    f"{emprestimo.aluno.nome} "
                    f"pegou "
                    f"{emprestimo.livro.titulo}"
                )


livro = Livro("Clean Code")
aluno = Aluno("Clara")

emprestimo = Emprestimo(aluno, livro)

biblioteca = Biblioteca()
biblioteca.adicionar_emprestimo(emprestimo)

biblioteca.listar_emprestimos_ativos()

emprestimo.marcar_como_devolvido()
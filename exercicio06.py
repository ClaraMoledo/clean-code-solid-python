# Exercício 6 —  Aplicando SRP em um sistema de relatório

class GeradorDados:
    def gerar_dados(self):
        return ["Produto A", "Produto B", "Produto C"]


class FormatadorRelatorio:
    def formatar(self, dados):
        return "\n".join(dados)


class SalvadorArquivo:
    def salvar(self, conteudo):
        with open("relatorio.txt", "w") as arquivo:
            arquivo.write(conteudo)


# Uso do sistema
gerador = GeradorDados()
formatador = FormatadorRelatorio()
salvador = SalvadorArquivo()

dados = gerador.gerar_dados()
relatorio = formatador.formatar(dados)

salvador.salvar(relatorio)

print(relatorio)
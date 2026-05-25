# Exercício 6 —  Aplicando SRP em um sistema de relatório

class GeradorDadosRelatorio:
    def gerar_dados(self) -> list[str]:
        return ["Produto A", "Produto B", "Produto C"]
 
 
class FormataRelatorio:
    def formatar(self, dados: list[str]) -> str:
        return "\n".join(dados)
 
 
class SalvadorArquivo:
    def salvar(self, conteudo: str, caminho: str) -> None:
        with open(caminho, "w") as arquivo:
            arquivo.write(conteudo)
        print(f"Arquivo salvo em: {caminho}")
 
 
# Exemplo de uso
print("\n=== Exercício 6 ===")
gerador = GeradorDadosRelatorio()
formatador = FormataRelatorio()
salvador = SalvadorArquivo()
 
dados = gerador.gerar_dados()
conteudo = formatador.formatar(dados)
salvador.salvar(conteudo, "relatorio.txt")
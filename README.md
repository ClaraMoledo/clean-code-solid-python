# 📚 Arquitetura e Projeto de Software
## Lista de Exercícios — Clean Code e SOLID com Python

Este repositório contém a resolução de exercícios práticos sobre os princípios de **Clean Code** e **SOLID** utilizando a linguagem Python.

O objetivo das atividades é desenvolver códigos mais organizados, reutilizáveis, legíveis e fáceis de manter.

---

# 🧠 Conteúdos abordados

- Clean Code
- Refatoração de código
- Responsabilidade Única (SRP)
- Open/Closed Principle (OCP)
- Liskov Substitution Principle (LSP)
- Interface Segregation Principle (ISP)
- Dependency Inversion Principle (DIP)
- Organização de classes e métodos
- Boas práticas em Python

---

# 🛠️ Tecnologias utilizadas

- Python 3

---

# 📂 Estrutura dos Exercícios

| Exercício | Tema |
|---|---|
| 1 | Nomes significativos |
| 2 | Removendo código duplicado |
| 3 | Responsabilidade única |
| 4 | Evitando números mágicos |
| 5 | Classe Cliente |
| 6 | Aplicando SRP |
| 7 | Aplicando OCP |
| 8 | Aplicando LSP |
| 9 | Evitando violação do LSP |
| 10 | Aplicando ISP |
| 11 | Aplicando DIP |
| 12 | Cadastro de produtos |
| 13 | Sistema de biblioteca |
| 14 | Sistema de pagamento |
| 15 | Mini projeto completo |

---

# 📌 Objetivos do Projeto

- Melhorar a legibilidade do código;
- Aplicar princípios SOLID na prática;
- Desenvolver códigos mais organizados;
- Evitar repetição desnecessária;
- Criar estruturas reutilizáveis e escaláveis.

---

# ▶️ Como executar os exercícios

1. Instale o Python 3 em seu computador;
2. Clone este repositório:

```bash
git clone https://github.com/ClaraMoledo/clean-code-solid-python.git
```

3. Acesse a pasta do projeto:

```bash
cd seu-repositorio
```

4. Execute o arquivo desejado:

```bash
python nome_do_arquivo.py
```

---

# 🧱 Princípios SOLID aplicados

## ✅ SRP — Single Responsibility Principle
Cada classe ou função possui apenas uma responsabilidade.

## ✅ OCP — Open/Closed Principle
O sistema permite adicionar novas funcionalidades sem alterar código existente.

## ✅ LSP — Liskov Substitution Principle
As subclasses podem substituir suas classes base sem causar erros.

## ✅ ISP — Interface Segregation Principle
Interfaces específicas foram criadas para evitar implementações desnecessárias.

## ✅ DIP — Dependency Inversion Principle
As classes dependem de abstrações e não de implementações concretas.

---

# 📖 Exemplo de execução

```python
pedido = Pedido(
    cliente,
    DescontoPadrao(),
    PagamentoPix(),
    EmailNotificador()
)

pedido.finalizar_pedido()
```

### Saída esperada:

```bash
Pagamento via Pix: R$ 360.0
E-mail enviado: Pedido finalizado para Clara
```

---

# 👨‍💻 Organização do Código

O projeto foi desenvolvido seguindo boas práticas de:

- Nomeação clara;
- Métodos pequenos;
- Separação de responsabilidades;
- Reutilização de código;
- Baixo acoplamento;
- Alta coesão.

---

# 📚 Aprendizados

Durante o desenvolvimento destes exercícios foi possível praticar:

- Refatoração de código;
- Modelagem orientada a objetos;
- Estruturação de sistemas;
- Aplicação prática dos princípios SOLID;
- Escrita de código limpo e sustentável.

---

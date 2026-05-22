# Exercício 9 — Evitando violação do LSP

class Ave:
    def emitir_som(self):
        print("Som da ave")


class AveVoadora(Ave):
    def voar(self):
        print("Voando")


class Aguia(AveVoadora):
    pass


class Pinguim(Ave):
    pass


aguia = Aguia()
aguia.voar()

pinguim = Pinguim()
pinguim.emitir_som()
class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class Fila:
    def __init__(self):
        self.front = None
        self.rear = None
        self.tamanho = 0

    def enfileirar(self, valor):
        novo = No(valor)

        if self.isEmpty():
            self.front = novo
        else:
            self.rear.proximo = novo

        self.rear = novo
        self.tamanho += 1

    def desenfileirar(self):
        if self.isEmpty():
            return None

        valor = self.front.valor
        self.front = self.front.proximo
        self.tamanho -= 1

        if self.front is None:
            self.rear = None

        return valor

    def peek(self):
        if self.isEmpty():
            return None
        return self.front.valor

    def get_front(self):
        return self.peek()

    def get_rear(self):
        if self.isEmpty():
            return None
        return self.rear.valor

    def size(self):
        return self.tamanho

    def isEmpty(self):
        return self.tamanho == 0

    def print(self):
        elementos = []
        atual = self.front

        while atual:
            elementos.append(atual.valor)
            atual = atual.proximo

        return elementos
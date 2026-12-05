from flask import Flask, render_template, request, redirect, url_for, flash
from fila import Fila

app = Flask(__name__)
app.secret_key = "chave-fila"

fila = Fila()


@app.route("/")
def index():
    return render_template(
        "index.html",
        elementos=fila.print(),
        tamanho=fila.size(),
        vazia=fila.isEmpty(),
        front=fila.get_front(),
        rear=fila.get_rear(),
        peek=fila.peek()
    )


@app.route("/enfileirar", methods=["POST"])
def enfileirar():
    valor = request.form.get("valor", "").strip()

    if valor:
        fila.enfileirar(valor)
        flash("Elemento adicionado com sucesso!")
    else:
        flash("Digite um valor!")

    return redirect(url_for("index"))


@app.route("/desenfileirar", methods=["POST"])
def desenfileirar():
    valor = fila.desenfileirar()

    if valor is None:
        flash("A fila está vazia!")
    else:
        flash(f"Elemento removido: {valor}")

    return redirect(url_for("index"))


@app.route("/consultar/<operacao>")
def consultar(operacao):
    if operacao == "peek":
        resultado = fila.peek()
        mensagem = f"Próximo elemento: {resultado}" if resultado is not None else "Fila vazia!"

    elif operacao == "front":
        resultado = fila.get_front()
        mensagem = f"Primeiro elemento: {resultado}" if resultado is not None else "Fila vazia!"

    elif operacao == "rear":
        resultado = fila.get_rear()
        mensagem = f"Último elemento: {resultado}" if resultado is not None else "Fila vazia!"

    elif operacao == "size":
        mensagem = f"Tamanho da fila: {fila.size()}"

    elif operacao == "isEmpty":
        mensagem = "A fila está vazia!" if fila.isEmpty() else "A fila não está vazia!"

    elif operacao == "print":
        mensagem = f"Elementos da fila: {' → '.join(fila.print())}" if not fila.isEmpty() else "Fila vazia!"

    else:
        mensagem = "Operação inválida!"

    flash(mensagem)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
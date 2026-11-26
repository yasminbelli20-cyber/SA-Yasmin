from flask import Flask, render_template, request, redirect, url_for
import os
os.system('cls')
app = Flask(__name__)

cardapio = {
    1: {"nome": "Hambúrguer Artesanal", "preco": 28.50},
    2: {"nome": "Pizza Calabresa (M)", "preco": 45.00},
    3: {"nome": "Porção de Batata Frita", "preco": 18.00},
    4: {"nome": "Refrigerante Lata", "preco": 6.50},
}
taxa_entrega = 8.00

# Guarda os itens escolhidos e o último pedido confirmado
carrinho = []
pedido_confirmado = None


@app.route("/", methods=["GET"])
def index():
    subtotal = sum(item["preco"] for item in carrinho)
    taxa_atual = taxa_entrega if subtotal > 0 else 0.0
    total = subtotal + taxa_atual

    return render_template(
        "index.html",
        cardapio=cardapio,
        carrinho=carrinho,
        subtotal=subtotal,
        taxa=taxa_atual,
        total=total,
        pedido_confirmado=pedido_confirmado,
    )


@app.route("/adicionar/<int:codigo>", methods=["POST"])
def adicionar(codigo):
    global pedido_confirmado
    pedido_confirmado = None  # Limpa comprovante anterior ao montar novo pedido

    if codigo in cardapio:
        carrinho.append(cardapio[codigo])

    return redirect(url_for("index"))


@app.route("/remover/<int:indice>", methods=["POST"])
def remover(indice):
    if 0 <= indice < len(carrinho):
        carrinho.pop(indice)

    return redirect(url_for("index"))


@app.route("/confirmar", methods=["POST"])
def confirmar():
    global pedido_confirmado
    endereco = request.form.get("endereco", "").strip()

    if not carrinho or not endereco:
        return redirect(url_for("index"))

    subtotal = sum(item["preco"] for item in carrinho)
    total = subtotal + taxa_entrega

    pedido_confirmado = {
        "itens": list(carrinho),
        "subtotal": subtotal,
        "taxa": taxa_entrega,
        "total": total,
        "endereco": endereco,
    }

    # Exibe o resumo no terminal do VS Code
    print("\n=== RESUMO DO PEDIDO ===")
    for item in carrinho:
        print(f"- {item['nome']}: R$ {item['preco']:.2f}")
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Taxa de entrega: R$ {taxa_entrega:.2f}")
    print(f"TOTAL A PAGAR: R$ {total:.2f}")
    print(f"Endereço de entrega: {endereco}")
    print("========================\n")

    carrinho.clear()
    return redirect(url_for("index") + "#comprovante")


if __name__ == "__main__":
    app.run(debug=True)

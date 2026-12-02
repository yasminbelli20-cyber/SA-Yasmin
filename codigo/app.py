from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

os.system('cls')
app = Flask(__name__)

DB_NAME = "delivery.db"
taxa_entrega = 8.00

carrinho = []
pedido_confirmado = None


def conectar_db():
    conexao = sqlite3.connect(DB_NAME)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    """Cria as tabelas e insere o cardápio inicial caso o banco ainda não exista."""
    conexao = conectar_db()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        endereco TEXT NOT NULL,
        subtotal REAL NOT NULL,
        taxa REAL NOT NULL,
        total REAL NOT NULL,
        data_pedido DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS itens_pedido (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pedido_id INTEGER NOT NULL,
        produto_nome TEXT NOT NULL,
        preco REAL NOT NULL,
        FOREIGN KEY (pedido_id) REFERENCES pedidos(id)
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM produtos")
    if cursor.fetchone()[0] == 0:
        produtos_iniciais = [
            ("Hambúrguer Artesanal", 28.50),
            ("Pizza Calabresa (M)", 45.00),
            ("Porção de Batata Frita", 18.00),
            ("Refrigerante Lata", 6.50),
        ]
        cursor.executemany(
            "INSERT INTO produtos (nome, preco) VALUES (?, ?)",
            produtos_iniciais
        )

    conexao.commit()
    conexao.close()


def carregar_cardapio():
    conexao = conectar_db()
    produtos = conexao.execute("SELECT id, nome, preco FROM produtos").fetchall()
    conexao.close()

    return {
        produto["id"]: {"nome": produto["nome"], "preco": produto["preco"]}
        for produto in produtos
    }


@app.route("/", methods=["GET"])
def index():
    cardapio = carregar_cardapio()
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
    pedido_confirmado = None

    cardapio = carregar_cardapio()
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

    conexao = conectar_db()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO pedidos (endereco, subtotal, taxa, total) VALUES (?, ?, ?, ?)",
        (endereco, subtotal, taxa_entrega, total),
    )
    pedido_id = cursor.lastrowid

    for item in carrinho:
        cursor.execute(
            "INSERT INTO itens_pedido (pedido_id, produto_nome, preco) VALUES (?, ?, ?)",
            (pedido_id, item["nome"], item["preco"]),
        )

    conexao.commit()
    conexao.close()

    pedido_confirmado = {
        "id": pedido_id,
        "itens": list(carrinho),
        "subtotal": subtotal,
        "taxa": taxa_entrega,
        "total": total,
        "endereco": endereco,
    }

    carrinho.clear()
    return redirect(url_for("index") + "#comprovante")


if __name__ == "__main__":
    inicializar_banco()
    app.run(debug=True)
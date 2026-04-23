from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import redis
import time

app = Flask(__name__)

# CONFIG BANCO
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://acme:acme@db:5432/acme'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# REDIS
cache = redis.Redis(host='redis', port=6379)

# MODEL PRODUTO
class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    preco = db.Column(db.Float)

# CONTADOR
def get_hit_count():
    retries = 3
    for _ in range(retries):
        try:
            return cache.incr('hits')
        except Exception:
            time.sleep(1)
    return None

@app.route('/')
def home():
    count = get_hit_count()
    return f"ACME Loja - visitas: {count}\n"

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    produtos = Produto.query.all()

    resultado = []
    for p in produtos:
        resultado.append({
            "id": p.id,
            "nome": p.nome,
            "preco": p.preco
        })

    return jsonify(resultado)

@app.route('/produtos', methods=['POST'])
def adicionar_produto():
    data = request.json

    if not data:
        return jsonify({"erro": "JSON inválido"}), 400

    produto = Produto(nome=data['nome'], preco=data['preco'])
    db.session.add(produto)
    db.session.commit()

    return jsonify({"mensagem": "Produto salvo no banco"}), 201

# CRIAR TABELAS
with app.app_context():
    db.create_all()

# 🔥 SEMPRE NO FINAL
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

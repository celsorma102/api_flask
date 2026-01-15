from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

# iniciar Flask
app = Flask(__name__)

# configuração do banco de dados (usando SQLite para simplicidade)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clientes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# modelo de dados para Cliente
class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(11), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    telefone = db.Column(db.String(20), unique=True, nullable=True)

    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "cpf": self.cpf, "email": self.email, "telefone": self.telefone}

# criar o banco de dados
with app.app_context():
    db.create_all()

# rota inicial
@app.route('/')
def home():
    return jsonify({"mensagem": "Bem-vindo à API de Clientes!"})

# READ - Obter todos os clientes
@app.route('/clientes', methods=['GET'])
def obter_clientes():
    clientes = Cliente.query.all()
    return jsonify([cliente.to_dict() for cliente in clientes])

# CREATE - Adicionar um novo cliente
@app.route('/clientes', methods=['POST'])
def adicionar_cliente():
    dados = request.json
    novo = Cliente(nome=dados['nome'], cpf=dados['cpf'], email=dados['email'], telefone=dados.get('telefone'))
    db.session.add(novo)
    db.session.commit()
    return jsonify(novo.to_dict()), 201

# UPDATE - Atualizar um cliente existente
@app.route('/clientes/<int:id>', methods=['PUT'])
def atualizar_cliente(id):
    dados = request.json
    cliente = Cliente.query.get(id)
    if cliente:
        cliente.nome = dados.get('nome', cliente.nome)
        cliente.cpf = dados.get('cpf', cliente.cpf)
        cliente.email = dados.get('email', cliente.email)
        cliente.telefone = dados.get('telefone', cliente.telefone)
        db.session.commit()
        return jsonify(cliente.to_dict())
    return jsonify({"mensagem": "Cliente não encontrado"}), 404
    
# DELETE - Remover um cliente
@app.route('/clientes/<int:id>', methods=['DELETE'])
def remover_cliente(id):
    cliente = Cliente.query.get(id)
    if cliente:
        db.session.delete(cliente)
        db.session.commit()
        return jsonify({"mensagem": "Cliente removido com sucesso"})
    return jsonify({"mensagem": "Cliente não encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)
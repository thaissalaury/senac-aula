from flask import Flask, jsonify, request

app = Flask(__name__)

# Banco de dados em memória
alunos = [
    {"id": 1, "nome": "Ana", "idade": 20},
    {"id": 2, "nome": "Carlos", "idade": 22},
    {"id": 3, "nome": "Beatriz", "idade": 19}
]

# ---------------------------
# GET - listar alunos
# ---------------------------
@app.route("/alunos", methods=["GET"])
def listar_alunos():
    return jsonify(alunos)

# ---------------------------
# GET - buscar aluno por id
# ---------------------------
@app.route("/alunos/<int:id>", methods=["GET"])
def buscar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            return jsonify(aluno)

    return jsonify({"erro": "Aluno não encontrado"}), 404

# ---------------------------
# POST - criar aluno
# ---------------------------
@app.route("/alunos", methods=["POST"])
def criar_aluno():
    dados = request.json

    # Gerar novo ID 
    if len(alunos) == 0:
        novo_id = 1
    else:
        ultimo_aluno = alunos[-1]
        novo_id = ultimo_aluno["id"] + 1

    novo_aluno = {
        "id": novo_id,
        "nome": dados["nome"],
        "idade": dados["idade"]
    }

    alunos.append(novo_aluno)
    return jsonify(novo_aluno), 201

# ---------------------------
# PUT - atualizar aluno
# ---------------------------
@app.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_aluno(id):
    dados = request.json

    for aluno in alunos:
        if aluno["id"] == id:
            aluno["nome"] = dados.get("nome", aluno["nome"])
            aluno["idade"] = dados.get("idade", aluno["idade"])
            return jsonify(aluno)

    return jsonify({"erro": "Aluno não encontrado"}), 404

# ---------------------------
# DELETE - remover aluno
# ---------------------------
@app.route("/alunos/<int:id>", methods=["DELETE"])
def deletar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            alunos.remove(aluno)
            return jsonify({"mensagem": "Aluno removido com sucesso"})

    return jsonify({"erro": "Aluno não encontrado"}), 404

# ---------------------------
# GET - estatísticas (regra de negócio)
# ---------------------------
@app.route("/alunos/estatisticas", methods=["GET"])
def estatisticas_alunos():
    if len(alunos) == 0:
        return jsonify({"mensagem": "Nenhum aluno cadastrado"})

    total = len(alunos)

    aluno_mais_novo = alunos[0]
    aluno_mais_velho = alunos[0]

    soma_idades = 0

    for aluno in alunos:
        soma_idades += aluno["idade"]

        if aluno["idade"] < aluno_mais_novo["idade"]:
            aluno_mais_novo = aluno

        if aluno["idade"] > aluno_mais_velho["idade"]:
            aluno_mais_velho = aluno

    media_idade = soma_idades / total

    return jsonify({
        "total_alunos": total,
        "aluno_mais_novo": aluno_mais_novo,
        "aluno_mais_velho": aluno_mais_velho,
        "media_idade": round(media_idade, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)

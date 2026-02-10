from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)
DATABASE = "alunos.db"


# ---------------------------
# Função para conexão
# ---------------------------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # permite acessar colunas por nome
    return conn


# ---------------------------
# Criar tabela (1ª execução)
# ---------------------------
def criar_tabela():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# ---------------------------
# GET - listar alunos
# ---------------------------
@app.route("/alunos", methods=["GET"])
def listar_alunos():
    conn = get_db_connection()
    alunos = conn.execute("SELECT * FROM alunos").fetchall()
    conn.close()

    return jsonify([dict(aluno) for aluno in alunos])


# ---------------------------
# GET - buscar aluno por id
# ---------------------------
@app.route("/alunos/<int:id>", methods=["GET"])
def buscar_aluno(id):
    conn = get_db_connection()
    aluno = conn.execute(
        "SELECT * FROM alunos WHERE id = ?", (id,)
    ).fetchone()
    conn.close()

    if aluno is None:
        return jsonify({"erro": "Aluno não encontrado"}), 404

    return jsonify(dict(aluno))


# ---------------------------
# POST - criar aluno
# ---------------------------
@app.route("/alunos", methods=["POST"])
def criar_aluno():
    dados = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO alunos (nome, idade) VALUES (?, ?)",
        (dados["nome"], dados["idade"])
    )

    conn.commit()
    novo_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "id": novo_id,
        "nome": dados["nome"],
        "idade": dados["idade"]
    }), 201


# ---------------------------
# PUT - atualizar aluno
# ---------------------------
@app.route("/alunos/<int:id>", methods=["PUT"])
def atualizar_aluno(id):
    dados = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    aluno = cursor.execute(
        "SELECT * FROM alunos WHERE id = ?", (id,)
    ).fetchone()

    if aluno is None:
        conn.close()
        return jsonify({"erro": "Aluno não encontrado"}), 404

    nome = dados.get("nome", aluno["nome"])
    idade = dados.get("idade", aluno["idade"])

    cursor.execute(
        "UPDATE alunos SET nome = ?, idade = ? WHERE id = ?",
        (nome, idade, id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "id": id,
        "nome": nome,
        "idade": idade
    })


# ---------------------------
# DELETE - remover aluno
# ---------------------------
@app.route("/alunos/<int:id>", methods=["DELETE"])
def deletar_aluno(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM alunos WHERE id = ?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"erro": "Aluno não encontrado"}), 404

    conn.close()
    return jsonify({"mensagem": "Aluno removido com sucesso"})


# ---------------------------
# GET - estatísticas
# ---------------------------
@app.route("/alunos/estatisticas", methods=["GET"])
def estatisticas():
    conn = get_db_connection()
    alunos = conn.execute("SELECT * FROM alunos").fetchall()
    conn.close()

    if len(alunos) == 0:
        return jsonify({"mensagem": "Nenhum aluno cadastrado"})

    total = len(alunos)
    idades = [aluno["idade"] for aluno in alunos]

    aluno_mais_novo = min(alunos, key=lambda a: a["idade"])
    aluno_mais_velho = max(alunos, key=lambda a: a["idade"])

    media = sum(idades) / total

    return jsonify({
        "total_alunos": total,
        "aluno_mais_novo": dict(aluno_mais_novo),
        "aluno_mais_velho": dict(aluno_mais_velho),
        "media_idade": round(media, 2)
    })


# ---------------------------
# Inicialização
# ---------------------------
if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)
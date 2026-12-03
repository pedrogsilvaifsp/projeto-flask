
from flask import Flask, render_template
import mysql.connector
import os

app = Flask(__name__)


def conectar_banco():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "meu_banco"),
        user=os.getenv("DB_USER", "flaskuser"),
        password=os.getenv("DB_PASSWORD", "")
    )


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.route("/contato")
def contato():
    return render_template("contato.html")


@app.route("/alunos")
def alunos():
    conexao = None
    cursor = None

    try:
        conexao = conectar_banco()
        cursor = conexao.cursor(dictionary=True)

        cursor.execute("SELECT * FROM alunos")
        dados = cursor.fetchall()

        return render_template("alunos.html", alunos=dados)

    except mysql.connector.Error as erro:
        return f"Erro ao consultar o banco de dados: {erro}", 500

    finally:
        if cursor:
            cursor.close()

        if conexao and conexao.is_connected():
            conexao.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

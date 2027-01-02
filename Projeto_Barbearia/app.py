import os

from flask import Flask, abort, redirect, render_template, request, session, url_for
from db import get_db_connection
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or "dev-secret-key-change-me"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/servicos")
def servicos():
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM servicos ORDER BY id")
            servicos = cursor.fetchall()
    finally:
        connection.close()

    return render_template("servicos.html", servicos=servicos)


@app.route("/contactos")
def contactos():
    return render_template("contactos.html")


@app.route("/historia")
def historia():
    return render_template("historia.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("barbeiro_id"):
        return redirect(url_for("agenda"))

    mensagem = None
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        if not email or not senha:
            mensagem = "Preencha o email e a senha."
        else:
            connection = get_db_connection()
            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id, nome, email, senha_hash
                        FROM barbeiros
                        WHERE email = %s
                        """,
                        (email,),
                    )
                    barbeiro = cursor.fetchone()
            finally:
                connection.close()

            if barbeiro and check_password_hash(barbeiro["senha_hash"], senha):
                session.clear()
                session["barbeiro_id"] = barbeiro["id"]
                session["barbeiro_nome"] = barbeiro["nome"]
                return redirect(url_for("agenda"))

            mensagem = "Email ou senha incorretos."

    return render_template("login.html", mensagem=mensagem, email=email)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/agenda")
def agenda():
    if not session.get("barbeiro_id"):
        return redirect(url_for("login"))

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    marcacoes.id,
                    clientes.nome AS cliente_nome,
                    clientes.telefone,
                    servicos.nome AS servico_nome,
                    servicos.preco,
                    DATE_FORMAT(marcacoes.data_marcacao, '%%d/%%m/%%Y')
                        AS data_marcacao,
                    TIME_FORMAT(marcacoes.hora_marcacao, '%%H:%%i')
                        AS hora_marcacao,
                    marcacoes.estado
                FROM marcacoes
                JOIN clientes ON marcacoes.cliente_id = clientes.id
                JOIN servicos ON marcacoes.servico_id = servicos.id
                WHERE marcacoes.barbeiro_id = %s
                ORDER BY marcacoes.data_marcacao, marcacoes.hora_marcacao
                """,
                (session["barbeiro_id"],),
            )
            marcacoes = cursor.fetchall()
    finally:
        connection.close()

    return render_template("agenda.html", marcacoes=marcacoes)


@app.route("/agenda/<int:marcacao_id>/estado", methods=["POST"])
def alterar_estado_marcacao(marcacao_id):
    if not session.get("barbeiro_id"):
        return redirect(url_for("login"))

    estado = request.form.get("estado", "")
    if estado not in ("confirmada", "cancelada"):
        abort(400, description="Estado de marcação inválido.")

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id
                FROM marcacoes
                WHERE id = %s AND barbeiro_id = %s
                """,
                (marcacao_id, session["barbeiro_id"]),
            )
            if cursor.fetchone() is None:
                abort(404)

            cursor.execute(
                """
                UPDATE marcacoes
                SET estado = %s
                WHERE id = %s AND barbeiro_id = %s
                """,
                (estado, marcacao_id, session["barbeiro_id"]),
            )
        connection.commit()
    finally:
        connection.close()

    return redirect(url_for("agenda"))


@app.route("/marcacoes", methods=["GET", "POST"])
def marcacoes():
    servicos = []
    barbeiros = []
    mensagem = None
    tipo_mensagem = None
    form_data = {
        "nome": request.form.get("nome", "").strip(),
        "telefone": request.form.get("telefone", "").strip(),
        "email": request.form.get("email", "").strip(),
        "servico_id": request.form.get("servico_id", "").strip(),
        "barbeiro_id": request.form.get("barbeiro_id", "").strip(),
        "data_marcacao": request.form.get("data_marcacao", "").strip(),
        "hora_marcacao": request.form.get("hora_marcacao", "").strip(),
    }
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM servicos ORDER BY id")
            servicos = cursor.fetchall()
            cursor.execute("SELECT id, nome FROM barbeiros ORDER BY nome")
            barbeiros = cursor.fetchall()

            if request.method == "POST":
                campos_obrigatorios = (
                    "nome",
                    "telefone",
                    "servico_id",
                    "barbeiro_id",
                    "data_marcacao",
                    "hora_marcacao",
                )
                if any(not form_data[campo] for campo in campos_obrigatorios):
                    mensagem = "Preencha todos os campos obrigatórios."
                    tipo_mensagem = "erro"
                else:
                    try:
                        servico_id = int(form_data["servico_id"])
                        barbeiro_id = int(form_data["barbeiro_id"])
                    except ValueError:
                        mensagem = "Selecione um serviço e um barbeiro válidos."
                        tipo_mensagem = "erro"
                    else:
                        cursor.execute(
                            "SELECT id FROM servicos WHERE id = %s",
                            (servico_id,),
                        )
                        if cursor.fetchone() is None:
                            mensagem = "Selecione um serviço e um barbeiro válidos."
                            tipo_mensagem = "erro"
                        else:
                            cursor.execute(
                                "SELECT id FROM barbeiros WHERE id = %s",
                                (barbeiro_id,),
                            )
                            if cursor.fetchone() is None:
                                mensagem = "Selecione um serviço e um barbeiro válidos."
                                tipo_mensagem = "erro"
                            else:
                                cursor.execute(
                                    """
                                    SELECT id FROM marcacoes
                                    WHERE data_marcacao = %s
                                      AND hora_marcacao = %s
                                      AND barbeiro_id = %s
                                      AND estado != 'cancelada'
                                    LIMIT 1
                                    """,
                                    (
                                        form_data["data_marcacao"],
                                        form_data["hora_marcacao"],
                                        barbeiro_id,
                                    ),
                                )
                                if cursor.fetchone() is not None:
                                    mensagem = (
                                        "Este horário já está ocupado para este barbeiro. "
                                        "Escolha outra data ou hora."
                                    )
                                    tipo_mensagem = "erro"
                                else:
                                    cursor.execute(
                                        """
                                        INSERT INTO clientes (nome, telefone, email)
                                        VALUES (%s, %s, %s)
                                        """,
                                        (
                                            form_data["nome"],
                                            form_data["telefone"],
                                            form_data["email"] or None,
                                        ),
                                    )
                                    cliente_id = cursor.lastrowid
                                    cursor.execute(
                                        """
                                        INSERT INTO marcacoes (
                                            cliente_id,
                                            servico_id,
                                            barbeiro_id,
                                            data_marcacao,
                                            hora_marcacao,
                                            estado
                                        )
                                        VALUES (%s, %s, %s, %s, %s, 'pendente')
                                        """,
                                        (
                                            cliente_id,
                                            servico_id,
                                            barbeiro_id,
                                            form_data["data_marcacao"],
                                            form_data["hora_marcacao"],
                                        ),
                                    )
                                    connection.commit()
                                    mensagem = (
                                        "Marcação guardada com sucesso. "
                                        "Aguardamos a sua visita!"
                                    )
                                    tipo_mensagem = "sucesso"
    finally:
        connection.close()

    return render_template(
        "marcacoes.html",
        servicos=servicos,
        barbeiros=barbeiros,
        mensagem=mensagem,
        tipo_mensagem=tipo_mensagem,
        form_data=form_data,
    )


if __name__ == "__main__":
    app.run()

from flask import Flask, abort, redirect, render_template, request, url_for
from db import get_db_connection

app = Flask(__name__)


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


@app.route("/agenda")
def agenda():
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
                    DATE_FORMAT(marcacoes.data_marcacao, '%d/%m/%Y')
                        AS data_marcacao,
                    TIME_FORMAT(marcacoes.hora_marcacao, '%H:%i')
                        AS hora_marcacao,
                    marcacoes.estado
                FROM marcacoes
                JOIN clientes ON marcacoes.cliente_id = clientes.id
                JOIN servicos ON marcacoes.servico_id = servicos.id
                ORDER BY marcacoes.data_marcacao, marcacoes.hora_marcacao
                """
            )
            marcacoes = cursor.fetchall()
    finally:
        connection.close()

    return render_template("agenda.html", marcacoes=marcacoes)


@app.route("/agenda/<int:marcacao_id>/estado", methods=["POST"])
def alterar_estado_marcacao(marcacao_id):
    estado = request.form.get("estado", "")
    if estado not in ("confirmada", "cancelada"):
        abort(400, description="Estado de marcação inválido.")

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "UPDATE marcacoes SET estado = %s WHERE id = %s",
                (estado, marcacao_id),
            )
        connection.commit()
    finally:
        connection.close()

    return redirect(url_for("agenda"))


@app.route("/marcacoes", methods=["GET", "POST"])
def marcacoes():
    servicos = []
    mensagem = None
    tipo_mensagem = None
    form_data = {
        "nome": request.form.get("nome", "").strip(),
        "telefone": request.form.get("telefone", "").strip(),
        "email": request.form.get("email", "").strip(),
        "servico_id": request.form.get("servico_id", "").strip(),
        "data_marcacao": request.form.get("data_marcacao", "").strip(),
        "hora_marcacao": request.form.get("hora_marcacao", "").strip(),
    }
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM servicos ORDER BY id")
            servicos = cursor.fetchall()

            if request.method == "POST":
                campos_obrigatorios = (
                    "nome",
                    "telefone",
                    "servico_id",
                    "data_marcacao",
                    "hora_marcacao",
                )
                if any(not form_data[campo] for campo in campos_obrigatorios):
                    mensagem = "Preencha todos os campos obrigatórios."
                    tipo_mensagem = "erro"
                else:
                    try:
                        servico_id = int(form_data["servico_id"])
                    except ValueError:
                        mensagem = "Selecione um serviço válido."
                        tipo_mensagem = "erro"
                    else:
                        cursor.execute(
                            "SELECT id FROM servicos WHERE id = %s",
                            (servico_id,),
                        )
                        if cursor.fetchone() is None:
                            mensagem = "Selecione um serviço válido."
                            tipo_mensagem = "erro"
                        else:
                            cursor.execute(
                                """
                                SELECT id FROM marcacoes
                                WHERE data_marcacao = %s
                                  AND hora_marcacao = %s
                                  AND estado != 'cancelada'
                                LIMIT 1
                                """,
                                (
                                    form_data["data_marcacao"],
                                    form_data["hora_marcacao"],
                                ),
                            )
                            if cursor.fetchone() is not None:
                                mensagem = (
                                    "Este horário já está ocupado. "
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
                                        data_marcacao,
                                        hora_marcacao,
                                        estado
                                    )
                                    VALUES (%s, %s, %s, %s, 'pendente')
                                    """,
                                    (
                                        cliente_id,
                                        servico_id,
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
        mensagem=mensagem,
        tipo_mensagem=tipo_mensagem,
        form_data=form_data,
    )


if __name__ == "__main__":
    app.run()

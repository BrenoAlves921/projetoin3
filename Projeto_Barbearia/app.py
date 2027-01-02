from flask import Flask, render_template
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


if __name__ == "__main__":
    app.run()

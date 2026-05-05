from flask import Flask, render_template, request
from entidades.sorteo import Sorteo

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sorteo")
def sorteo():
    return render_template("sorteo.html", resultado = None)

@app.route("/sorteo_ganador", methods=["POST"])
def realizar_sorteo():
    try:
        num1 = int(request.form.get["num1"])
        num2 = int(request.form.get["num2"])
        num3 = int(request.form.get["num3"])
        premio = int(request.form.get["premio"])
        sorteo = Sorteo(num1, num2, num3, premio)
        resultado = sorteo.realizar_sorteo()
        return render_template("sorteo.html", resultado=resultado)
    except ValueError:
        return render_template("sorteo.html", resultado = None)

if __name__ == "__main__":
    app.run()
from flask import Flask, render_template

app = Flask(__name__)

partidos = [
    {
        "equipo1": "Argentina",
        "equipo2": "Brasil",
        "resultado": "2 - 1"
    },
    {
        "equipo1": "España",
        "equipo2": "Francia",
        "resultado": "1 - 1"
    },
    {
        "equipo1": "Ecuador",
        "equipo2": "Alemania",
        "resultado": "3 - 2"
    }
]

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        partidos=partidos
    )

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
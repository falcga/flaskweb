from flask import Flask

app = Flask(__name__)


@app.route("/")
def mission_name() -> str:
    return "Миссия Колонизация Марса"


@app.route("/index")
def mission_motto() -> str:
    return "И на Марсе будут яблони цвести!"


@app.route("/promotion")
def promotion() -> str:
    lines = [
        "Человечество вырастает из детства.",
        "Человечеству мала одна планета.",
        "Мы сделаем обитаемыми безжизненные пока планеты.",
        "И начнем с Марса!",
        "Присоединяйся!",
    ]
    return "<br>".join(lines)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)

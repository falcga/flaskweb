from flask import Flask, render_template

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


@app.route("/image_mars")
def image_mars() -> str:
    return render_template("image_mars.html")


@app.route("/promotion_image")
def promotion_image() -> str:
    lines = [
        "Человечество вырастает из детства.",
        "Человечеству мала одна планета.",
        "Мы сделаем обитаемыми безжизненные пока планеты.",
        "И начнем с Марса!",
        "Присоединяйся!",
    ]
    return render_template("promotion_image.html", promotions=lines)


@app.route("/astronaut_selection")
def astronaut_selection() -> str:
    return render_template("astronaut_selection.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)

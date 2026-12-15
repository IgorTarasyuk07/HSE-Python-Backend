from pathlib import Path

from dotenv import dotenv_values
from flask import Flask, Response, jsonify, request

from controllers import operation

app = Flask(__name__)
config = dotenv_values(Path(__file__).with_name(".env"))


def get_port() -> int:
    return int(config.get("PORT") or "5000")


@app.get("/")
def server_info() -> str:
    return "My server"


@app.get("/author")
def author() -> Response:
    return jsonify(name="Игорь Тарасюк", course=2, age=19)


@app.get("/sum")
def runner() -> Response:
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify(sum=operation(a, b))


if __name__ == "__main__":
    debug = (config.get("DEBUG") or "").lower() == "true"
    app.run(debug=debug, port=get_port())

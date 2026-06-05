from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/cancion", methods=["GET"])
def cancion():
    return jsonify({
        "Nombre": "Carlos Mauricio Blanco Valencia",
        "Cancion_Favorita": "Lamento Boliviano"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)

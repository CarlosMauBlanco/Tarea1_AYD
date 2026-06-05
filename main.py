from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/album", methods=["GET"])
def cancion():
    return jsonify({
        "Nombre": "Carlos Mauricio Blanco Valencia",
        "Album_Favorito": "Balas Perdidas"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)

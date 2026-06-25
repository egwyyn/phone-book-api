# Telefon Rehberi API - Flask Uygulaması
from flask import Flask, jsonify, request
from data import kisi_listesi

app = Flask(__name__)


@app.route("/get", methods=["GET"])
def kisi_ara():
    isim = request.args.get("isim", "").strip()

    if not isim:
        return jsonify({"hata": "'isim' parametresi zorunludur."}), 400

    sonuclar = [
        k for k in kisi_listesi
        if k["isim"].lower() == isim.lower()
    ]

    if not sonuclar:
        return jsonify({"hata": f"'{isim}' adında kişi bulunamadı."}), 404

    return jsonify(sonuclar), 200


@app.errorhandler(404)
def not_found(e):
    return jsonify({"hata": "Geçersiz endpoint."}), 404


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, request, jsonify

app = Flask(__name__)

def predict(url):
    if "login" in url:
        return "Phishing"
    return "Safe"

@app.route('/predict', methods=['POST'])
def predict_api():
    data = request.get_json()
    return jsonify({"result": predict(data['url'])})

app.run(host='0.0.0.0', port=5000)
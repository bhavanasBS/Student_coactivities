from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/')
def home():
    return jsonify({"message": "Hello from Flask app!"})

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    # Sample logic: assume input has a field "number"
    if not data or 'number' not in data:
        return jsonify({'error': 'Missing "number" in input'}), 400

    num = data['number']
    result = num * 2  # Example logic
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

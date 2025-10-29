from flask import Flask, request, jsonify
import pickle
import time
import os

MODEL_PATH = os.environ.get("MODEL_PATH", "model/dummy_model.pkl")

def load_model(path=MODEL_PATH):
    try:
        with open(path, "rb") as f:
            model = pickle.load(f)
    except Exception:
        model = {"name": "dummy", "version": "0.0"}
    return model

app = Flask(__name__)
model = load_model()

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model": model.get("name", "dummy")})

@app.route("/predict", methods=["POST"])
def predict():
    start = time.time()
    data = request.json
    # dummy prediction logic (replace with model.predict)
    time.sleep(0.05)
    result = {"prediction": 0, "confidence": 0.5}
    latency_ms = int((time.time() - start) * 1000)
    return jsonify({"result": result, "latency_ms": latency_ms})

# Expose Prometheus metrics endpoint via prometheus_client WSGI
try:
    from prometheus_client import Summary, Counter, make_wsgi_app
    from werkzeug.middleware.dispatcher import DispatcherMiddleware
    REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')
    app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
        '/metrics': make_wsgi_app()
    })
except Exception:
    # prometheus dependency not installed
    pass

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))

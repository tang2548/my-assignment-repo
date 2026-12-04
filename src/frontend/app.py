from flask import Flask, render_template
import json
import os

app = Flask(__name__)
STATUS_FILE = '/data/status.json'

@app.route('/')
def index():
    servers = []
    if os.path.exists(STATUS_FILE):
        try:
            with open(STATUS_FILE, 'r', encoding='utf-8') as f:
                servers = json.load(f)
        except Exception:
            pass
    return render_template('index.html', servers=servers)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
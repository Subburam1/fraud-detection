from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>Test App Running!</h1><p>Flask is working correctly.</p>'

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
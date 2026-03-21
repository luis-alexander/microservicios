from flask import Flask, jsonify, request

app = Flask(__name__)

# Api basica para ilustrar 
@app.route('/api/sumar', methods=['POST'])

# -*- coding: utf-8 -*-

from flask import Flask, request, jsonify
from maestro import process_report, searchPDF, generate_prompt_embeddings
import os
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/api/processReport', methods=['POST'])
def processReport():
    data = request.json
    print("Processing report:", data['file_name'])
    try:
        process_report(data['file_name'], data['report_id'])
        return jsonify({'successful': True})
    except Exception as e:
        return jsonify({'successful': False, 'errorMessage': e})

@app.route('/api/generatePromptEmbeddings', methods=['POST'])
def generatePromptEmbeddings():
    body = request.json
    return jsonify({'success': generate_prompt_embeddings(body['prompt_ids'])})

@app.route('/api/searchPDF', methods=['GET'])
def getResultOfPDFSearching():
    report_id = request.args.get('report_id')
    prompt = request.args.get('prompt')
    similarities = searchPDF(report_id, prompt)
    return jsonify(similarities)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=os.getenv("FLASK_PORT"), debug=True)
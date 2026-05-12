from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
print(f"数据目录：{DATA_DIR}")
print(f"目录存在：{os.path.exists(DATA_DIR)}")

@app.route('/api/articles', methods=['GET'])
def get_articles():
    if not os.path.exists(DATA_DIR):
        return jsonify([])
    
    json_files = [f for f in os.listdir(DATA_DIR) if f.startswith('rss_raw_') and f.endswith('.json')]
    if not json_files:
        return jsonify([])
    
    latest_file = sorted(json_files)[-1]
    filepath = os.path.join(DATA_DIR, latest_file)
    print(f"读取文件：{filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        articles = json.load(f)
    
    return jsonify(articles)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'data_dir': DATA_DIR, 'exists': os.path.exists(DATA_DIR)})

if __name__ == '__main__':
    print("启动 API 服务...")
    app.run(host='0.0.0.0', port=4000, debug=False)
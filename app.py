from flask import Flask, render_template, jsonify, request
import os
from pathlib import Path
from tasks import move_jpgs, extract_emails, scrape_title

app = Flask(__name__, template_folder='templates', static_folder='static')
BASE_DIR = Path(__file__).parent
INPUT_DIR = BASE_DIR / 'input'
OUTPUT_DIR = BASE_DIR / 'output'
INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/tasks')
def list_tasks():
    return jsonify(["move_jpgs", "extract_emails", "scrape_title"])


@app.route('/api/run', methods=['POST'])
def run_task():
    data = request.json or {}
    task = data.get('task')
    try:
        if task == 'move_jpgs':
            # default folders inside project
            src = data.get('src') or str(INPUT_DIR / 'images')
            dst = data.get('dst') or str(OUTPUT_DIR / 'images')
            os.makedirs(src, exist_ok=True)
            moved = move_jpgs(src, dst)
            return jsonify({'status': 'ok', 'moved': moved})
        elif task == 'extract_emails':
            inp = data.get('input') or str(BASE_DIR / 'sample_emails.txt')
            out = data.get('out') or str(OUTPUT_DIR / 'emails.txt')
            res = extract_emails(inp, out)
            return jsonify({'status': 'ok', 'result': res})
        elif task == 'scrape_title':
            url = data.get('url') or 'https://example.com'
            out = data.get('out') or str(OUTPUT_DIR / 'title.txt')
            res = scrape_title(url, out)
            return jsonify({'status': 'ok', 'result': res})
        else:
            return jsonify({'status': 'error', 'message': 'Unknown task'}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
